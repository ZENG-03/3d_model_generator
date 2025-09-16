#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
创建简单的齿轮模型
生成明显的齿轮齿形，便于在Blender中查看
"""

import math
import numpy as np
import trimesh


def create_simple_gear(teeth=8, diameter=50, thickness=10):
    """创建简单的齿轮模型，齿形明显"""
    
    # 计算齿轮几何参数
    module = diameter / teeth  # 模数
    pitch_diameter = module * teeth  # 节圆直径
    addendum = module * 1.5  # 齿顶高（增大）
    dedendum = module * 1.2  # 齿根高（增大）
    outside_radius = pitch_diameter / 2 + addendum  # 外径
    root_radius = pitch_diameter / 2 - dedendum  # 根径
    pitch_radius = pitch_diameter / 2  # 节圆半径
    
    vertices = []
    faces = []
    
    # 生成齿轮轮廓点
    points_per_tooth = 8  # 每个齿的点数
    total_points = teeth * points_per_tooth
    
    # 底部顶点
    for i in range(total_points):
        angle = 2 * math.pi * i / total_points
        tooth_angle = 2 * math.pi / teeth
        tooth_position = (i % points_per_tooth) / points_per_tooth
        
        # 计算齿形 - 简单的梯形齿
        if tooth_position < 0.2:  # 齿根
            radius = root_radius
        elif tooth_position < 0.4:  # 齿侧上升
            t = (tooth_position - 0.2) / 0.2
            radius = root_radius + t * (pitch_radius - root_radius)
        elif tooth_position < 0.6:  # 齿顶
            radius = outside_radius
        elif tooth_position < 0.8:  # 齿侧下降
            t = (tooth_position - 0.6) / 0.2
            radius = outside_radius - t * (outside_radius - pitch_radius)
        else:  # 齿根（下降）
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
        
        # 计算齿形 - 简单的梯形齿
        if tooth_position < 0.2:  # 齿根
            radius = root_radius
        elif tooth_position < 0.4:  # 齿侧上升
            t = (tooth_position - 0.2) / 0.2
            radius = root_radius + t * (pitch_radius - root_radius)
        elif tooth_position < 0.6:  # 齿顶
            radius = outside_radius
        elif tooth_position < 0.8:  # 齿侧下降
            t = (tooth_position - 0.6) / 0.2
            radius = outside_radius - t * (outside_radius - pitch_radius)
        else:  # 齿根（下降）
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
    
    return trimesh.Trimesh(vertices=np.array(vertices, dtype=np.float64), 
                          faces=np.array(faces, dtype=np.int64))


def main():
    """主函数"""
    print("创建简单的齿轮模型")
    print("=" * 40)
    
    # 创建不同参数的齿轮
    gear_configs = [
        {'teeth': 4, 'diameter': 50, 'thickness': 15, 'name': '4齿齿轮'},
        {'teeth': 6, 'diameter': 50, 'thickness': 15, 'name': '6齿齿轮'},
        {'teeth': 8, 'diameter': 50, 'thickness': 15, 'name': '8齿齿轮'},
        {'teeth': 12, 'diameter': 50, 'thickness': 15, 'name': '12齿齿轮'},
    ]
    
    for config in gear_configs:
        print(f"生成{config['name']}...")
        mesh = create_simple_gear(
            teeth=config['teeth'],
            diameter=config['diameter'],
            thickness=config['thickness']
        )
        
        filename = f"simple_gear_{config['teeth']}t.stl"
        mesh.export(filename)
        print(f"  ✓ 已保存到: {filename}")
        print(f"  ✓ 顶点数: {len(mesh.vertices)}, 面片数: {len(mesh.faces)}")
    
    print("\n所有齿轮生成完成！")
    print("现在您可以在Blender中导入这些STL文件查看明显的齿轮形状。")


if __name__ == "__main__":
    main()
