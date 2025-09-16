#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
STL文件校验器
检测3D模型中的常见问题，确保模型适合3D打印
"""

import numpy as np
import trimesh
from typing import List, Dict, Any


class STLValidator:
    """STL文件校验器"""
    
    def __init__(self):
        self.validation_rules = {
            'manifold': True,           # 流形检查
            'watertight': True,         # 水密性检查
            'normals_consistent': True, # 法向量一致性
            'no_degenerate_faces': True, # 无退化面
            'no_duplicate_faces': True,  # 无重复面
            'min_thickness': 0.5,       # 最小壁厚(mm)
            'max_overhang': 45.0,       # 最大悬垂角度(度)
            'min_feature_size': 0.2     # 最小特征尺寸(mm)
        }
    
    def validate_mesh(self, mesh: trimesh.Trimesh) -> List[Dict[str, Any]]:
        """
        校验网格模型
        
        Args:
            mesh: trimesh网格对象
        
        Returns:
            List[Dict]: 问题列表，每个问题包含类型、描述和严重程度
        """
        issues = []
        
        # 基本几何检查
        issues.extend(self._check_basic_geometry(mesh))
        
        # 流形检查
        if self.validation_rules['manifold']:
            issues.extend(self._check_manifold(mesh))
        
        # 水密性检查
        if self.validation_rules['watertight']:
            issues.extend(self._check_watertight(mesh))
        
        # 法向量检查
        if self.validation_rules['normals_consistent']:
            issues.extend(self._check_normals(mesh))
        
        # 面片质量检查
        if self.validation_rules['no_degenerate_faces']:
            issues.extend(self._check_degenerate_faces(mesh))
        
        if self.validation_rules['no_duplicate_faces']:
            issues.extend(self._check_duplicate_faces(mesh))
        
        # 3D打印特定检查
        issues.extend(self._check_printability(mesh))
        
        return issues
    
    def _check_basic_geometry(self, mesh: trimesh.Trimesh) -> List[Dict[str, Any]]:
        """检查基本几何属性"""
        issues = []
        
        # 检查是否有面片
        if len(mesh.faces) == 0:
            issues.append({
                'type': 'no_faces',
                'description': '模型没有面片',
                'severity': 'critical',
                'fixable': False
            })
        
        # 检查是否有顶点
        if len(mesh.vertices) == 0:
            issues.append({
                'type': 'no_vertices',
                'description': '模型没有顶点',
                'severity': 'critical',
                'fixable': False
            })
        
        # 检查模型尺寸
        bounds = mesh.bounds
        size = bounds[1] - bounds[0]
        
        if np.any(size < 0.1):
            issues.append({
                'type': 'too_small',
                'description': f'模型尺寸过小: {size}mm',
                'severity': 'warning',
                'fixable': False
            })
        
        if np.any(size > 1000):
            issues.append({
                'type': 'too_large',
                'description': f'模型尺寸过大: {size}mm',
                'severity': 'warning',
                'fixable': False
            })
        
        return issues
    
    def _check_manifold(self, mesh: trimesh.Trimesh) -> List[Dict[str, Any]]:
        """检查流形性"""
        issues = []
        
        # 检查非流形边
        try:
            non_manifold_edges = mesh.edges_unique[mesh.nonmanifold_edges]
            if len(non_manifold_edges) > 0:
                issues.append({
                    'type': 'non_manifold_edges',
                    'description': f'发现 {len(non_manifold_edges)} 条非流形边',
                    'severity': 'error',
                    'fixable': True,
                    'count': len(non_manifold_edges)
                })
        except AttributeError:
            # 新版本的trimesh可能没有这个属性
            pass
        
        # 检查非流形顶点
        try:
            non_manifold_vertices = mesh.nonmanifold_vertices
            if len(non_manifold_vertices) > 0:
                issues.append({
                    'type': 'non_manifold_vertices',
                    'description': f'发现 {len(non_manifold_vertices)} 个非流形顶点',
                    'severity': 'error',
                    'fixable': True,
                    'count': len(non_manifold_vertices)
                })
        except AttributeError:
            # 新版本的trimesh可能没有这个属性
            pass
        
        return issues
    
    def _check_watertight(self, mesh: trimesh.Trimesh) -> List[Dict[str, Any]]:
        """检查水密性"""
        issues = []
        
        # 检查边界边
        try:
            boundary_edges = mesh.edges_unique[mesh.boundary_edges]
            if len(boundary_edges) > 0:
                issues.append({
                    'type': 'boundary_edges',
                    'description': f'发现 {len(boundary_edges)} 条边界边，模型不是水密的',
                    'severity': 'error',
                    'fixable': True,
                    'count': len(boundary_edges)
                })
        except AttributeError:
            # 新版本的trimesh可能没有这个属性
            pass
        
        # 检查孔洞
        try:
            holes = mesh.fill_holes()
            if holes is not None and len(holes.faces) > len(mesh.faces):
                issues.append({
                    'type': 'holes',
                    'description': '模型存在孔洞',
                    'severity': 'error',
                    'fixable': True
                })
        except Exception:
            # 如果填充孔洞失败，可能表示模型有问题
            pass
        
        return issues
    
    def _check_normals(self, mesh: trimesh.Trimesh) -> List[Dict[str, Any]]:
        """检查法向量一致性"""
        issues = []
        
        # 检查法向量是否一致
        if not mesh.is_winding_consistent:
            issues.append({
                'type': 'inconsistent_normals',
                'description': '面片法向量不一致',
                'severity': 'error',
                'fixable': True
            })
        
        return issues
    
    def _check_degenerate_faces(self, mesh: trimesh.Trimesh) -> List[Dict[str, Any]]:
        """检查退化面"""
        issues = []
        
        # 检查面积为零的面片
        face_areas = mesh.area_faces
        zero_area_faces = np.where(face_areas < 1e-10)[0]
        
        if len(zero_area_faces) > 0:
            issues.append({
                'type': 'degenerate_faces',
                'description': f'发现 {len(zero_area_faces)} 个退化面（面积为零）',
                'severity': 'error',
                'fixable': True,
                'count': len(zero_area_faces)
            })
        
        return issues
    
    def _check_duplicate_faces(self, mesh: trimesh.Trimesh) -> List[Dict[str, Any]]:
        """检查重复面"""
        issues = []
        
        # 检查重复面片
        face_hashes = []
        for face in mesh.faces:
            # 创建面的哈希值（排序后的顶点索引）
            face_hash = tuple(sorted(face))
            face_hashes.append(face_hash)
        
        unique_faces = set(face_hashes)
        if len(unique_faces) < len(mesh.faces):
            duplicate_count = len(mesh.faces) - len(unique_faces)
            issues.append({
                'type': 'duplicate_faces',
                'description': f'发现 {duplicate_count} 个重复面片',
                'severity': 'warning',
                'fixable': True,
                'count': duplicate_count
            })
        
        return issues
    
    def _check_printability(self, mesh: trimesh.Trimesh) -> List[Dict[str, Any]]:
        """检查3D打印适用性"""
        issues = []
        
        # 检查壁厚
        issues.extend(self._check_wall_thickness(mesh))
        
        # 检查悬垂
        issues.extend(self._check_overhangs(mesh))
        
        # 检查特征尺寸
        issues.extend(self._check_feature_size(mesh))
        
        return issues
    
    def _check_wall_thickness(self, mesh: trimesh.Trimesh) -> List[Dict[str, Any]]:
        """检查壁厚"""
        issues = []
        min_thickness = self.validation_rules['min_thickness']
        
        # 简化的壁厚检查（实际应用中需要更复杂的算法）
        # 这里我们检查模型的最小尺寸
        bounds = mesh.bounds
        size = bounds[1] - bounds[0]
        min_dimension = np.min(size)
        
        if min_dimension < min_thickness:
            issues.append({
                'type': 'thin_walls',
                'description': f'模型最小尺寸 {min_dimension:.2f}mm 小于推荐最小壁厚 {min_thickness}mm',
                'severity': 'warning',
                'fixable': False
            })
        
        return issues
    
    def _check_overhangs(self, mesh: trimesh.Trimesh) -> List[Dict[str, Any]]:
        """检查悬垂"""
        issues = []
        max_overhang = self.validation_rules['max_overhang']
        
        # 简化的悬垂检查
        # 实际应用中需要分析每个面片相对于打印方向的角度
        # 这里我们提供一个基本的检查框架
        
        # 计算面片法向量与垂直方向的夹角
        face_normals = mesh.face_normals
        vertical = np.array([0, 0, 1])
        
        angles = np.arccos(np.abs(np.dot(face_normals, vertical)))
        angles_degrees = np.degrees(angles)
        
        steep_faces = np.where(angles_degrees > max_overhang)[0]
        
        if len(steep_faces) > 0:
            max_angle = np.max(angles_degrees)
            issues.append({
                'type': 'steep_overhangs',
                'description': f'发现 {len(steep_faces)} 个面片角度超过 {max_overhang}°，最大角度 {max_angle:.1f}°',
                'severity': 'warning',
                'fixable': False,
                'count': len(steep_faces)
            })
        
        return issues
    
    def _check_feature_size(self, mesh: trimesh.Trimesh) -> List[Dict[str, Any]]:
        """检查特征尺寸"""
        issues = []
        min_feature_size = self.validation_rules['min_feature_size']
        
        # 检查边长度
        try:
            edge_lengths = mesh.edges_unique_length
            short_edges = np.where(edge_lengths < min_feature_size)[0]
            
            if len(short_edges) > 0:
                min_edge_length = np.min(edge_lengths)
                issues.append({
                    'type': 'small_features',
                    'description': f'发现 {len(short_edges)} 条短边，最短边长度 {min_edge_length:.3f}mm',
                    'severity': 'warning',
                    'fixable': False,
                    'count': len(short_edges)
                })
        except AttributeError:
            # 新版本的trimesh可能没有这个属性
            pass
        
        return issues
    
    def get_validation_summary(self, issues: List[Dict[str, Any]]) -> Dict[str, Any]:
        """获取校验摘要"""
        summary = {
            'total_issues': len(issues),
            'critical': 0,
            'error': 0,
            'warning': 0,
            'fixable': 0,
            'unfixable': 0
        }
        
        for issue in issues:
            severity = issue.get('severity', 'unknown')
            if severity in summary:
                summary[severity] += 1
            
            if issue.get('fixable', False):
                summary['fixable'] += 1
            else:
                summary['unfixable'] += 1
        
        return summary
