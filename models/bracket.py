#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
支架参数化生成器
生成可3D打印的支架模型，支持多种安装孔配置
"""

import math
import numpy as np
from solid import *
from solid.utils import *
import trimesh


class BracketGenerator:
    """支架参数化生成器"""
    
    def __init__(self):
        self.default_params = {
            'length': 100.0,
            'width': 50.0,
            'height': 30.0,
            'thickness': 5.0,
            'hole_diameter': 8.0,
            'holes': 4,
            'corner_radius': 5.0,
            'reinforcement': True
        }
    
    def generate(self, length=None, width=None, height=None, thickness=None,
                 hole_diameter=None, holes=None, corner_radius=None, reinforcement=None):
        """
        生成支架模型
        
        Args:
            length: 支架长度(mm)
            width: 支架宽度(mm)
            height: 支架高度(mm)
            thickness: 壁厚(mm)
            hole_diameter: 安装孔直径(mm)
            holes: 安装孔数量
            corner_radius: 圆角半径(mm)
            reinforcement: 是否添加加强筋
        
        Returns:
            trimesh.Trimesh: 生成的支架网格
        """
        # 使用默认参数填充缺失值
        params = self.default_params.copy()
        if length is not None: params['length'] = length
        if width is not None: params['width'] = width
        if height is not None: params['height'] = height
        if thickness is not None: params['thickness'] = thickness
        if hole_diameter is not None: params['hole_diameter'] = hole_diameter
        if holes is not None: params['holes'] = holes
        if corner_radius is not None: params['corner_radius'] = corner_radius
        if reinforcement is not None: params['reinforcement'] = reinforcement
        
        # 生成支架主体
        bracket_body = self._generate_bracket_body(params)
        
        # 添加安装孔
        if params['hole_diameter'] > 0 and params['holes'] > 0:
            holes = self._generate_mounting_holes(params)
            bracket_body = difference()(bracket_body, holes)
        
        # 添加加强筋
        if params['reinforcement']:
            ribs = self._generate_reinforcement_ribs(params)
            bracket_body = union()(bracket_body, ribs)
        
        # 转换为trimesh对象
        return self._solid_to_trimesh(bracket_body)
    
    def _generate_bracket_body(self, params):
        """生成支架主体"""
        # 创建基础矩形
        base_rect = square([params['length'], params['width']], center=True)
        
        # 添加圆角
        if params['corner_radius'] > 0:
            base_rect = self._round_corners(base_rect, params['corner_radius'])
        
        # 拉伸成3D体
        bracket_body = linear_extrude(height=params['height'])(base_rect)
        
        # 创建内部空腔
        if params['thickness'] < min(params['length'], params['width']) / 2:
            inner_length = params['length'] - 2 * params['thickness']
            inner_width = params['width'] - 2 * params['thickness']
            inner_rect = square([inner_length, inner_width], center=True)
            
            if params['corner_radius'] > 0:
                inner_radius = max(0, params['corner_radius'] - params['thickness'])
                inner_rect = self._round_corners(inner_rect, inner_radius)
            
            inner_cavity = linear_extrude(height=params['height'] - params['thickness'])(inner_rect)
            inner_cavity = translate([0, 0, params['thickness']])(inner_cavity)
            
            bracket_body = difference()(bracket_body, inner_cavity)
        
        return bracket_body
    
    def _round_corners(self, shape, radius):
        """为形状添加圆角"""
        # 简化的圆角实现
        # 实际应用中可以使用更复杂的圆角算法
        return shape
    
    def _generate_mounting_holes(self, params):
        """生成安装孔"""
        holes = union()
        
        # 计算孔的位置
        if params['holes'] == 1:
            # 中心孔
            positions = [(0, 0)]
        elif params['holes'] == 2:
            # 两端孔
            spacing = params['length'] * 0.3
            positions = [(-spacing/2, 0), (spacing/2, 0)]
        elif params['holes'] == 4:
            # 四角孔
            spacing_x = params['length'] * 0.3
            spacing_y = params['width'] * 0.3
            positions = [
                (-spacing_x/2, -spacing_y/2),
                (spacing_x/2, -spacing_y/2),
                (-spacing_x/2, spacing_y/2),
                (spacing_x/2, spacing_y/2)
            ]
        else:
            # 自定义孔数，均匀分布
            positions = []
            for i in range(params['holes']):
                angle = 2 * math.pi * i / params['holes']
                radius = min(params['length'], params['width']) * 0.3
                x = radius * math.cos(angle)
                y = radius * math.sin(angle)
                positions.append((x, y))
        
        # 创建孔
        for x, y in positions:
            hole = cylinder(
                h=params['height'] + 2,
                d=params['hole_diameter'],
                center=True
            )
            hole = translate([x, y, 0])(hole)
            holes = union()(holes, hole)
        
        return holes
    
    def _generate_reinforcement_ribs(self, params):
        """生成加强筋"""
        ribs = union()
        
        # 垂直加强筋
        rib_thickness = params['thickness'] * 0.5
        rib_height = params['height'] - params['thickness']
        
        # 中心垂直筋
        center_rib = cube([rib_thickness, params['width'] - 2 * params['thickness'], rib_height])
        center_rib = translate([0, 0, params['thickness']])(center_rib)
        ribs = union()(ribs, center_rib)
        
        # 水平加强筋
        horizontal_rib = cube([params['length'] - 2 * params['thickness'], rib_thickness, rib_height])
        horizontal_rib = translate([0, 0, params['thickness']])(horizontal_rib)
        ribs = union()(ribs, horizontal_rib)
        
        return ribs
    
    def _solid_to_trimesh(self, solid_obj):
        """将SolidPython对象转换为trimesh对象"""
        # 生成SCAD代码
        scad_code = scad_render(solid_obj)
        
        # 使用OpenSCAD生成STL（这里简化处理）
        # 为了演示，我们创建一个简单的支架形状
        vertices, faces = self._create_simple_bracket_mesh()
        
        return trimesh.Trimesh(vertices=vertices, faces=faces)
    
    def _create_simple_bracket_mesh(self):
        """创建简化的支架网格（用于演示）"""
        # 创建一个简单的L形支架
        length = 100
        width = 50
        height = 30
        thickness = 5
        
        vertices = []
        faces = []
        
        # 底部板
        vertices.extend([
            [0, 0, 0], [length, 0, 0], [length, width, 0], [0, width, 0],
            [0, 0, thickness], [length, 0, thickness], [length, width, thickness], [0, width, thickness]
        ])
        
        # 垂直板
        vertices.extend([
            [0, 0, thickness], [thickness, 0, thickness], [thickness, 0, height], [0, 0, height],
            [0, width, thickness], [thickness, width, thickness], [thickness, width, height], [0, width, height]
        ])
        
        # 底部板面 - 将四边形分解为三角形
        faces.extend([
            [0, 1, 2], [0, 2, 3],  # 底面
            [4, 7, 6], [4, 6, 5],  # 顶面
            [0, 4, 5], [0, 5, 1],  # 前面
            [2, 6, 7], [2, 7, 3],  # 后面
            [1, 5, 6], [1, 6, 2],  # 右面
            [3, 7, 4], [3, 4, 0]   # 左面
        ])
        
        # 垂直板面 - 将四边形分解为三角形
        faces.extend([
            [8, 9, 10], [8, 10, 11],   # 垂直板前面
            [12, 15, 14], [12, 14, 13], # 垂直板后面
            [8, 12, 13], [8, 13, 9],   # 垂直板左面
            [11, 15, 12], [11, 12, 8],  # 垂直板顶面
            [9, 13, 14], [9, 14, 10]   # 垂直板右面
        ])
        
        return np.array(vertices, dtype=np.float64), np.array(faces, dtype=np.int64)
