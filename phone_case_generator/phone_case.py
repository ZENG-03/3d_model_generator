#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
手机壳参数化生成器
"""

import math
import numpy as np
import trimesh


class PhoneCaseGenerator:
    """手机壳参数化生成器"""
    
    def __init__(self):
        self.default_params = {
            'phone_length': 150.0,
            'phone_width': 75.0,
            'phone_height': 8.0,
            'case_thickness': 2.0,
            'border_height': 3.0,
            'corner_radius': 8.0
        }
    
    def generate(self, phone_length=None, phone_width=None, phone_height=None,
                 case_thickness=None, border_height=None, corner_radius=None):
        """生成手机壳模型"""
        params = self.default_params.copy()
        if phone_length is not None: params['phone_length'] = phone_length
        if phone_width is not None: params['phone_width'] = phone_width
        if phone_height is not None: params['phone_height'] = phone_height
        if case_thickness is not None: params['case_thickness'] = case_thickness
        if border_height is not None: params['border_height'] = border_height
        if corner_radius is not None: params['corner_radius'] = corner_radius
        
        return self._create_phone_case(params)
    
    def _create_phone_case(self, params):
        """创建手机壳"""
        length = params['phone_length'] + 2 * params['case_thickness']
        width = params['phone_width'] + 2 * params['case_thickness']
        height = params['phone_height'] + params['case_thickness']
        corner_radius = params['corner_radius']
        
        vertices = []
        faces = []
        
        # 生成圆角矩形的顶点
        segments = 16
        total_segments = segments * 4 + 4
        
        # 底部顶点
        for i in range(total_segments):
            x, y = self._get_rounded_rectangle_point(i, total_segments, length, width, corner_radius)
            vertices.append([x, y, 0])
        
        # 顶部顶点
        for i in range(total_segments):
            x, y = self._get_rounded_rectangle_point(i, total_segments, length, width, corner_radius)
            vertices.append([x, y, height])
        
        # 生成面片
        # 底部面
        center_bottom = len(vertices)
        vertices.append([0, 0, 0])
        for i in range(total_segments - 2):
            faces.append([center_bottom, i, i + 1])
        faces.append([center_bottom, total_segments - 1, 0])
        
        # 顶部面
        center_top = len(vertices)
        vertices.append([0, 0, height])
        for i in range(total_segments - 2):
            faces.append([center_top, total_segments + i + 1, total_segments + i])
        faces.append([center_top, total_segments, total_segments + total_segments - 1])
        
        # 侧面
        for i in range(total_segments):
            next_i = (i + 1) % total_segments
            faces.append([i, next_i, total_segments + next_i])
            faces.append([i, total_segments + next_i, total_segments + i])
        
        return trimesh.Trimesh(vertices=np.array(vertices, dtype=np.float64),
                              faces=np.array(faces, dtype=np.int64))
    
    def _get_rounded_rectangle_point(self, index, total_segments, length, width, corner_radius):
        """获取圆角矩形上的点坐标"""
        segments_per_corner = total_segments // 4
        corner = index // segments_per_corner
        segment_in_corner = index % segments_per_corner
        
        if corner == 0:  # 右下角
            if segment_in_corner == 0:
                return length/2, -width/2
            elif segment_in_corner == segments_per_corner - 1:
                return length/2 - corner_radius, -width/2
            else:
                angle = math.pi/2 * (segment_in_corner / (segments_per_corner - 1))
                return length/2 - corner_radius + corner_radius * math.cos(angle), -width/2 + corner_radius * math.sin(angle)
        elif corner == 1:  # 左下角
            if segment_in_corner == 0:
                return -length/2, -width/2
            elif segment_in_corner == segments_per_corner - 1:
                return -length/2, -width/2 + corner_radius
            else:
                angle = math.pi * (segment_in_corner / (segments_per_corner - 1))
                return -length/2 + corner_radius * math.cos(angle), -width/2 + corner_radius * math.sin(angle)
        elif corner == 2:  # 左上角
            if segment_in_corner == 0:
                return -length/2, width/2
            elif segment_in_corner == segments_per_corner - 1:
                return -length/2 + corner_radius, width/2
            else:
                angle = 3*math.pi/2 * (segment_in_corner / (segments_per_corner - 1))
                return -length/2 + corner_radius * math.cos(angle), width/2 + corner_radius * math.sin(angle)
        else:  # 右上角
            if segment_in_corner == 0:
                return length/2, width/2
            elif segment_in_corner == segments_per_corner - 1:
                return length/2, width/2 - corner_radius
            else:
                angle = 2*math.pi * (segment_in_corner / (segments_per_corner - 1))
                return length/2 + corner_radius * math.cos(angle), width/2 + corner_radius * math.sin(angle)


def main():
    """主函数"""
    print("手机壳参数化生成器")
    print("=" * 40)
    
    generator = PhoneCaseGenerator()
    
    # 生成不同尺寸的手机壳
    case_configs = [
        {
            'name': 'iPhone 14 Pro',
            'params': {
                'phone_length': 147.5,
                'phone_width': 71.5,
                'phone_height': 7.85,
                'case_thickness': 2.5
            }
        },
        {
            'name': 'Samsung Galaxy S23',
            'params': {
                'phone_length': 146.3,
                'phone_width': 70.9,
                'phone_height': 7.6,
                'case_thickness': 2.0
            }
        },
        {
            'name': '通用手机壳',
            'params': {
                'phone_length': 150.0,
                'phone_width': 75.0,
                'phone_height': 8.0,
                'case_thickness': 2.0
            }
        }
    ]
    
    for config in case_configs:
        print(f"生成{config['name']}...")
        mesh = generator.generate(**config['params'])
        
        filename = f"phone_case_{config['name'].replace(' ', '_')}.stl"
        mesh.export(filename)
        print(f"  ✓ 已保存到: {filename}")
        print(f"  ✓ 顶点数: {len(mesh.vertices)}, 面片数: {len(mesh.faces)}")
    
    print("\n所有手机壳生成完成！")


if __name__ == "__main__":
    main()
