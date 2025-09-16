#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
网格修复器
自动修复3D模型中的常见问题，确保模型适合3D打印
"""

import numpy as np
import trimesh
from typing import List, Dict, Any


class MeshRepair:
    """网格修复器"""
    
    def __init__(self):
        self.repair_options = {
            'fill_holes': True,           # 填充孔洞
            'remove_duplicates': True,    # 移除重复面
            'fix_normals': True,          # 修复法向量
            'remove_degenerate': True,    # 移除退化面
            'merge_vertices': True,       # 合并重复顶点
            'smooth': False,              # 平滑处理
            'tolerance': 1e-6             # 容差
        }
    
    def repair_mesh(self, mesh: trimesh.Trimesh, issues: List[Dict[str, Any]]) -> trimesh.Trimesh:
        """
        修复网格模型
        
        Args:
            mesh: 原始网格
            issues: 检测到的问题列表
        
        Returns:
            trimesh.Trimesh: 修复后的网格
        """
        repaired_mesh = mesh.copy()
        
        # 根据问题类型进行修复
        for issue in issues:
            issue_type = issue.get('type')
            
            if issue_type == 'boundary_edges' and self.repair_options['fill_holes']:
                result = self._fill_holes(repaired_mesh)
                if result is not None:
                    repaired_mesh = result
            
            elif issue_type == 'duplicate_faces' and self.repair_options['remove_duplicates']:
                result = self._remove_duplicate_faces(repaired_mesh)
                if result is not None:
                    repaired_mesh = result
            
            elif issue_type == 'inconsistent_normals' and self.repair_options['fix_normals']:
                result = self._fix_normals(repaired_mesh)
                if result is not None:
                    repaired_mesh = result
            
            elif issue_type == 'degenerate_faces' and self.repair_options['remove_degenerate']:
                result = self._remove_degenerate_faces(repaired_mesh)
                if result is not None:
                    repaired_mesh = result
            
            elif issue_type == 'non_manifold_edges' or issue_type == 'non_manifold_vertices':
                result = self._fix_manifold_issues(repaired_mesh)
                if result is not None:
                    repaired_mesh = result
        
        # 通用修复步骤
        if self.repair_options['merge_vertices']:
            result = self._merge_vertices(repaired_mesh)
            if result is not None:
                repaired_mesh = result
        
        if self.repair_options['smooth']:
            result = self._smooth_mesh(repaired_mesh)
            if result is not None:
                repaired_mesh = result
        
        return repaired_mesh
    
    def _fill_holes(self, mesh: trimesh.Trimesh) -> trimesh.Trimesh:
        """填充孔洞"""
        try:
            # 使用trimesh的内置方法填充孔洞
            filled_mesh = mesh.fill_holes()
            if filled_mesh is not None:
                return filled_mesh
        except Exception as e:
            print(f"填充孔洞时出错: {e}")
        
        return mesh
    
    def _remove_duplicate_faces(self, mesh: trimesh.Trimesh) -> trimesh.Trimesh:
        """移除重复面"""
        try:
            # 创建面片哈希值
            face_hashes = []
            unique_faces = []
            unique_face_indices = []
            
            for i, face in enumerate(mesh.faces):
                # 创建面的哈希值（排序后的顶点索引）
                face_hash = tuple(sorted(face))
                
                if face_hash not in face_hashes:
                    face_hashes.append(face_hash)
                    unique_faces.append(face)
                    unique_face_indices.append(i)
            
            if len(unique_faces) < len(mesh.faces):
                # 创建新的网格，只包含唯一面片
                new_mesh = trimesh.Trimesh(
                    vertices=mesh.vertices,
                    faces=unique_faces
                )
                return new_mesh
        
        except Exception as e:
            print(f"移除重复面时出错: {e}")
        
        return mesh
    
    def _fix_normals(self, mesh: trimesh.Trimesh) -> trimesh.Trimesh:
        """修复法向量"""
        try:
            # 确保法向量一致
            if not mesh.is_winding_consistent:
                # 翻转不一致的面片
                mesh.fix_normals()
            
            # 确保法向量指向外部
            mesh.fix_normals()
        
        except Exception as e:
            print(f"修复法向量时出错: {e}")
            # 如果修复失败，返回原始网格
            return mesh
        
        return mesh
    
    def _remove_degenerate_faces(self, mesh: trimesh.Trimesh) -> trimesh.Trimesh:
        """移除退化面"""
        try:
            # 计算面片面积
            face_areas = mesh.area_faces
            
            # 找到非退化面片
            valid_faces = face_areas > self.repair_options['tolerance']
            
            if np.any(~valid_faces):
                # 移除退化面片
                valid_face_indices = np.where(valid_faces)[0]
                new_mesh = trimesh.Trimesh(
                    vertices=mesh.vertices,
                    faces=mesh.faces[valid_face_indices]
                )
                return new_mesh
        
        except Exception as e:
            print(f"移除退化面时出错: {e}")
        
        return mesh
    
    def _fix_manifold_issues(self, mesh: trimesh.Trimesh) -> trimesh.Trimesh:
        """修复流形问题"""
        try:
            # 尝试修复非流形边
            try:
                if len(mesh.nonmanifold_edges) > 0:
                    # 移除非流形边相关的面片
                    problematic_faces = self._find_problematic_faces(mesh)
                    if len(problematic_faces) > 0:
                        valid_faces = np.ones(len(mesh.faces), dtype=bool)
                        valid_faces[problematic_faces] = False
                        
                        new_mesh = trimesh.Trimesh(
                            vertices=mesh.vertices,
                            faces=mesh.faces[valid_faces]
                        )
                        return new_mesh
            except AttributeError:
                pass
            
            # 尝试修复非流形顶点
            try:
                if len(mesh.nonmanifold_vertices) > 0:
                    # 移除包含非流形顶点的面片
                    problematic_faces = self._find_faces_with_vertices(mesh, mesh.nonmanifold_vertices)
                    if len(problematic_faces) > 0:
                        valid_faces = np.ones(len(mesh.faces), dtype=bool)
                        valid_faces[problematic_faces] = False
                        
                        new_mesh = trimesh.Trimesh(
                            vertices=mesh.vertices,
                            faces=mesh.faces[valid_faces]
                        )
                        return new_mesh
            except AttributeError:
                pass
        
        except Exception as e:
            print(f"修复流形问题时出错: {e}")
        
        return mesh
    
    def _find_problematic_faces(self, mesh: trimesh.Trimesh) -> np.ndarray:
        """找到与非流形边相关的面片"""
        problematic_faces = set()
        
        try:
            for edge_idx in mesh.nonmanifold_edges:
                edge = mesh.edges_unique[edge_idx]
                # 找到包含这条边的所有面片
                edge_faces = mesh.face_adjacency_edges == edge_idx
                face_indices = np.where(edge_faces)[0]
                problematic_faces.update(face_indices)
        except AttributeError:
            pass
        
        return np.array(list(problematic_faces))
    
    def _find_faces_with_vertices(self, mesh: trimesh.Trimesh, vertex_indices: np.ndarray) -> np.ndarray:
        """找到包含指定顶点的面片"""
        problematic_faces = set()
        
        for vertex_idx in vertex_indices:
            # 找到包含这个顶点的所有面片
            face_indices = np.where(np.any(mesh.faces == vertex_idx, axis=1))[0]
            problematic_faces.update(face_indices)
        
        return np.array(list(problematic_faces))
    
    def _merge_vertices(self, mesh: trimesh.Trimesh) -> trimesh.Trimesh:
        """合并重复顶点"""
        try:
            # 使用trimesh的内置方法合并重复顶点
            merged_mesh = mesh.merge_vertices()
            return merged_mesh
        
        except Exception as e:
            print(f"合并顶点时出错: {e}")
        
        return mesh
    
    def _smooth_mesh(self, mesh: trimesh.Trimesh) -> trimesh.Trimesh:
        """平滑网格"""
        try:
            # 使用拉普拉斯平滑
            smoothed_vertices = mesh.vertices.copy()
            
            # 简单的拉普拉斯平滑
            for _ in range(3):  # 迭代次数
                for i in range(len(mesh.vertices)):
                    # 找到相邻顶点
                    connected_vertices = mesh.vertex_neighbors[i]
                    if len(connected_vertices) > 0:
                        # 计算相邻顶点的平均位置
                        avg_position = np.mean(mesh.vertices[connected_vertices], axis=0)
                        # 更新顶点位置
                        smoothed_vertices[i] = 0.5 * (mesh.vertices[i] + avg_position)
            
            new_mesh = trimesh.Trimesh(
                vertices=smoothed_vertices,
                faces=mesh.faces
            )
            return new_mesh
        
        except Exception as e:
            print(f"平滑网格时出错: {e}")
        
        return mesh
    
    def auto_repair(self, mesh: trimesh.Trimesh) -> trimesh.Trimesh:
        """
        自动修复网格（不依赖问题列表）
        
        Args:
            mesh: 原始网格
        
        Returns:
            trimesh.Trimesh: 修复后的网格
        """
        repaired_mesh = mesh.copy()
        
        # 基本修复步骤
        if self.repair_options['remove_degenerate']:
            repaired_mesh = self._remove_degenerate_faces(repaired_mesh)
        
        if self.repair_options['remove_duplicates']:
            repaired_mesh = self._remove_duplicate_faces(repaired_mesh)
        
        if self.repair_options['merge_vertices']:
            repaired_mesh = self._merge_vertices(repaired_mesh)
        
        if self.repair_options['fix_normals']:
            repaired_mesh = self._fix_normals(repaired_mesh)
        
        if self.repair_options['fill_holes']:
            repaired_mesh = self._fill_holes(repaired_mesh)
        
        if self.repair_options['smooth']:
            repaired_mesh = self._smooth_mesh(repaired_mesh)
        
        return repaired_mesh
    
    def get_repair_report(self, original_mesh: trimesh.Trimesh, repaired_mesh: trimesh.Trimesh) -> Dict[str, Any]:
        """获取修复报告"""
        report = {
            'original_vertices': len(original_mesh.vertices),
            'original_faces': len(original_mesh.faces),
            'repaired_vertices': len(repaired_mesh.vertices),
            'repaired_faces': len(repaired_mesh.faces),
            'vertices_removed': len(original_mesh.vertices) - len(repaired_mesh.vertices),
            'faces_removed': len(original_mesh.faces) - len(repaired_mesh.faces),
            'volume_change': repaired_mesh.volume - original_mesh.volume,
            'surface_area_change': repaired_mesh.area - original_mesh.area
        }
        
        return report
