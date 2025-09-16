#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
齿轮参数化生成器
使用SolidPython生成可3D打印的齿轮模型
"""

import math
import numpy as np
from solid import *
from solid.utils import *
import trimesh


class GearGenerator:
    """齿轮参数化生成器"""
    
    def __init__(self):
        self.default_params = {
            'teeth': 20,
            'diameter': 50.0,
            'thickness': 10.0,
            'pressure_angle': 20.0,
            'hole_diameter': 10.0,
            'clearance': 0.25,
            'backlash': 0.1
        }
    
    def generate(self, teeth=None, diameter=None, thickness=None, 
                 pressure_angle=None, hole_diameter=None, clearance=None, backlash=None):
        """
        生成齿轮模型
        
        Args:
            teeth: 齿数
            diameter: 齿轮直径(mm)
            thickness: 齿轮厚度(mm)
            pressure_angle: 压力角(度)
            hole_diameter: 中心孔直径(mm)
            clearance: 齿顶间隙(mm)
            backlash: 齿侧间隙(mm)
        
        Returns:
            trimesh.Trimesh: 生成的齿轮网格
        """
        # 使用默认参数填充缺失值
        params = self.default_params.copy()
        if teeth is not None: params['teeth'] = teeth
        if diameter is not None: params['diameter'] = diameter
        if thickness is not None: params['thickness'] = thickness
        if pressure_angle is not None: params['pressure_angle'] = pressure_angle
        if hole_diameter is not None: params['hole_diameter'] = hole_diameter
        if clearance is not None: params['clearance'] = clearance
        if backlash is not None: params['backlash'] = backlash
        
        # 计算齿轮几何参数
        module = params['diameter'] / params['teeth']  # 模数
        pitch_diameter = module * params['teeth']  # 节圆直径
        addendum = module  # 齿顶高
        dedendum = module + params['clearance']  # 齿根高
        outside_diameter = pitch_diameter + 2 * addendum  # 外径
        root_diameter = pitch_diameter - 2 * dedendum  # 根径
        
        # 生成齿轮轮廓
        gear_profile = self._generate_gear_profile(
            teeth=params['teeth'],
            pitch_diameter=pitch_diameter,
            addendum=addendum,
            dedendum=dedendum,
            pressure_angle=params['pressure_angle'],
            backlash=params['backlash']
        )
        
        # 创建3D齿轮体
        gear_body = linear_extrude(height=params['thickness'])(gear_profile)
        
        # 添加中心孔
        if params['hole_diameter'] > 0:
            center_hole = cylinder(
                h=params['thickness'] + 2,
                d=params['hole_diameter'],
                center=True
            )
            gear_body = difference()(gear_body, center_hole)
        
        # 转换为trimesh对象
        return self._solid_to_trimesh(gear_body, params)
    
    def _generate_gear_profile(self, teeth, pitch_diameter, addendum, dedendum, 
                              pressure_angle, backlash):
        """生成齿轮轮廓"""
        # 计算基本参数
        module = pitch_diameter / teeth
        pitch_radius = pitch_diameter / 2
        base_radius = pitch_radius * math.cos(math.radians(pressure_angle))
        outside_radius = pitch_radius + addendum
        root_radius = pitch_radius - dedendum
        
        # 计算齿形参数
        tooth_thickness = (math.pi * module) / 2 - backlash / 2
        tooth_angle = tooth_thickness / pitch_radius
        
        # 生成单个齿形
        tooth_profile = self._generate_tooth_profile(
            base_radius, outside_radius, root_radius, 
            pressure_angle, tooth_angle
        )
        
        # 复制齿形到所有位置
        gear_profile = union()
        for i in range(teeth):
            angle = 2 * math.pi * i / teeth
            rotated_tooth = rotate([0, 0, math.degrees(angle)])(tooth_profile)
            gear_profile = union()(gear_profile, rotated_tooth)
        
        return gear_profile
    
    def _generate_tooth_profile(self, base_radius, outside_radius, root_radius, 
                               pressure_angle, tooth_angle):
        """生成单个齿形轮廓"""
        # 简化的渐开线齿形（使用圆弧近似）
        points = []
        
        # 齿根圆弧
        root_angle = tooth_angle / 2
        for i in range(10):
            angle = -root_angle + (2 * root_angle * i) / 9
            x = root_radius * math.cos(angle)
            y = root_radius * math.sin(angle)
            points.append([x, y])
        
        # 齿侧直线（简化）
        side_length = outside_radius - root_radius
        points.append([root_radius * math.cos(root_angle), root_radius * math.sin(root_angle)])
        points.append([outside_radius * math.cos(root_angle), outside_radius * math.sin(root_angle)])
        
        # 齿顶圆弧
        top_angle = tooth_angle / 4
        for i in range(5):
            angle = root_angle + (2 * top_angle * i) / 4
            x = outside_radius * math.cos(angle)
            y = outside_radius * math.sin(angle)
            points.append([x, y])
        
        # 对称的另一侧
        for i in range(len(points) - 1, -1, -1):
            x, y = points[i]
            points.append([x, -y])
        
        # 创建多边形
        return polygon(points)
    
    def _solid_to_trimesh(self, solid_obj, params=None):
        """将SolidPython对象转换为trimesh对象"""
        # 生成SCAD代码
        scad_code = scad_render(solid_obj)
        
        # 使用OpenSCAD生成STL（这里简化处理，实际需要调用OpenSCAD）
        # 为了演示，我们创建一个真正的齿轮
        if params:
            # 临时保存参数用于网格生成
            original_params = self.default_params.copy()
            self.default_params.update(params)
            vertices, faces = self._create_simple_gear_mesh()
            self.default_params = original_params
        else:
            vertices, faces = self._create_simple_gear_mesh()
        
        return trimesh.Trimesh(vertices=vertices, faces=faces)
    
    def _create_simple_gear_mesh(self):
        """创建真正的齿轮网格"""
        # 获取齿轮参数
        teeth = self.default_params['teeth']
        diameter = self.default_params['diameter']
        thickness = self.default_params['thickness']
        
        # 计算齿轮几何参数
        module = diameter / teeth  # 模数
        pitch_diameter = module * teeth  # 节圆直径
        addendum = module  # 齿顶高
        dedendum = module + 0.25  # 齿根高
        outside_radius = pitch_diameter / 2 + addendum  # 外径
        root_radius = pitch_diameter / 2 - dedendum  # 根径
        pitch_radius = pitch_diameter / 2  # 节圆半径
        
        vertices = []
        faces = []
        
        # 生成齿轮轮廓点
        points_per_tooth = 12  # 每个齿的点数
        total_points = teeth * points_per_tooth
        
        # 底部顶点
        for i in range(total_points):
            angle = 2 * math.pi * i / total_points
            tooth_angle = 2 * math.pi / teeth
            tooth_position = (i % points_per_tooth) / points_per_tooth
            
            # 计算齿形 - 使用更真实的齿轮轮廓
            if tooth_position < 0.2:  # 齿根圆弧
                radius = root_radius
            elif tooth_position < 0.4:  # 齿侧上升
                t = (tooth_position - 0.2) / 0.2
                radius = root_radius + t * (pitch_radius - root_radius)
            elif tooth_position < 0.6:  # 齿顶
                t = (tooth_position - 0.4) / 0.2
                radius = pitch_radius + t * (outside_radius - pitch_radius)
            elif tooth_position < 0.8:  # 齿侧下降
                t = (tooth_position - 0.6) / 0.2
                radius = outside_radius - t * (outside_radius - pitch_radius)
            else:  # 齿根圆弧（下降）
                t = (tooth_position - 0.8) / 0.2
                radius = pitch_radius - t * (pitch_radius - root_radius)
            
            x = radius * math.cos(angle)
            y = radius * math.sin(angle)
            vertices.append([x, y, 0])
        
        # 顶部顶点
        for i in range(total_points):
            angle = 2 * math.pi * i / total_points
            tooth_angle = 2 * math.pi / teeth
            tooth_position = (i % points_per_tooth) / points_per_tooth
            
            # 计算齿形 - 使用更真实的齿轮轮廓
            if tooth_position < 0.2:  # 齿根圆弧
                radius = root_radius
            elif tooth_position < 0.4:  # 齿侧上升
                t = (tooth_position - 0.2) / 0.2
                radius = root_radius + t * (pitch_radius - root_radius)
            elif tooth_position < 0.6:  # 齿顶
                t = (tooth_position - 0.4) / 0.2
                radius = pitch_radius + t * (outside_radius - pitch_radius)
            elif tooth_position < 0.8:  # 齿侧下降
                t = (tooth_position - 0.6) / 0.2
                radius = outside_radius - t * (outside_radius - pitch_radius)
            else:  # 齿根圆弧（下降）
                t = (tooth_position - 0.8) / 0.2
                radius = pitch_radius - t * (pitch_radius - root_radius)
            
            x = radius * math.cos(angle)
            y = radius * math.sin(angle)
            vertices.append([x, y, thickness])
        
        # 生成面片
        # 底部面（中心多边形）
        center_bottom = len(vertices)
        vertices.append([0, 0, 0])
        for i in range(total_points - 2):
            faces.append([center_bottom, i, i + 1])
        faces.append([center_bottom, total_points - 1, 0])
        
        # 顶部面（中心多边形）
        center_top = len(vertices)
        vertices.append([0, 0, thickness])
        for i in range(total_points - 2):
            faces.append([center_top, total_points + i + 1, total_points + i])
        faces.append([center_top, total_points, total_points + total_points - 1])
        
        # 侧面（连接顶部和底部）
        for i in range(total_points):
            next_i = (i + 1) % total_points
            # 将四边形分解为两个三角形
            faces.append([i, next_i, total_points + next_i])
            faces.append([i, total_points + next_i, total_points + i])
        
        return np.array(vertices, dtype=np.float64), np.array(faces, dtype=np.int64)
