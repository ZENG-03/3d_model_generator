#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
真正的手机壳生成器
生成空心、有内凹、无顶盖的手机壳模型
"""

import math
import numpy as np
import trimesh


class RealPhoneCaseGenerator:
    """真正的手机壳生成器"""
    
    def __init__(self):
        self.default_params = {
            'phone_length': 150.0,
            'phone_width': 75.0,
            'phone_height': 8.0,
            'case_thickness': 2.0,
            'corner_radius': 8.0,
            'inner_depth': 1.0  # 内凹深度
        }
    
    def generate(self, phone_length=None, phone_width=None, phone_height=None,
                 case_thickness=None, corner_radius=None, inner_depth=None):
        """生成真正的手机壳模型"""
        params = self.default_params.copy()
        if phone_length is not None: params['phone_length'] = phone_length
        if phone_width is not None: params['phone_width'] = phone_width
        if phone_height is not None: params['phone_height'] = phone_height
        if case_thickness is not None: params['case_thickness'] = case_thickness
        if corner_radius is not None: params['corner_radius'] = corner_radius
        if inner_depth is not None: params['inner_depth'] = inner_depth
        
        return self._create_real_phone_case(params)
    
    def _create_real_phone_case(self, params):
        """创建真正的手机壳"""
        # 外尺寸（包含外壳厚度）
        outer_length = params['phone_length'] + 2 * params['case_thickness']
        outer_width = params['phone_width'] + 2 * params['case_thickness']
        outer_height = params['phone_height'] + params['case_thickness']
        
        # 内尺寸（手机实际尺寸）
        inner_length = params['phone_length']
        inner_width = params['phone_width']
        inner_height = params['phone_height'] - params['inner_depth']  # 内凹深度
        
        corner_radius = params['corner_radius']
        
        vertices = []
        faces = []
        
        # 生成圆角矩形的顶点
        segments = 12
        total_segments = segments * 4 + 4
        
        # 外圈底部顶点（手机壳外边缘）
        for i in range(total_segments):
            x, y = self._get_rounded_rectangle_point(i, total_segments, outer_length, outer_width, corner_radius)
            vertices.append([x, y, 0])
        
        # 外圈顶部顶点（手机壳外边缘顶部）
        for i in range(total_segments):
            x, y = self._get_rounded_rectangle_point(i, total_segments, outer_length, outer_width, corner_radius)
            vertices.append([x, y, outer_height])
        
        # 内圈底部顶点（手机壳内边缘）
        for i in range(total_segments):
            x, y = self._get_rounded_rectangle_point(i, total_segments, inner_length, inner_width, corner_radius)
            vertices.append([x, y, params['inner_depth']])  # 内凹深度
        
        # 内圈顶部顶点（手机壳内边缘顶部）
        for i in range(total_segments):
            x, y = self._get_rounded_rectangle_point(i, total_segments, inner_length, inner_width, corner_radius)
            vertices.append([x, y, inner_height])
        
        # 生成面片
        # 外圈侧面
        for i in range(total_segments):
            next_i = (i + 1) % total_segments
            faces.append([i, next_i, total_segments + next_i])
            faces.append([i, total_segments + next_i, total_segments + i])
        
        # 内圈侧面
        inner_start = total_segments * 2
        for i in range(total_segments):
            next_i = (i + 1) % total_segments
            faces.append([inner_start + i, inner_start + next_i, inner_start + total_segments + next_i])
            faces.append([inner_start + i, inner_start + total_segments + next_i, inner_start + total_segments + i])
        
        # 底部面（外圈到内圈的连接）
        for i in range(total_segments):
            next_i = (i + 1) % total_segments
            faces.append([i, inner_start + i, inner_start + next_i])
            faces.append([i, inner_start + next_i, next_i])
        
        # 顶部面（外圈到内圈的连接，但留出开口）
        for i in range(total_segments):
            next_i = (i + 1) % total_segments
            faces.append([total_segments + i, total_segments + next_i, inner_start + total_segments + next_i])
            faces.append([total_segments + i, inner_start + total_segments + next_i, inner_start + total_segments + i])
        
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
    print("真正的手机壳生成器")
    print("=" * 40)
    
    generator = RealPhoneCaseGenerator()
    
    # 生成不同尺寸的手机壳
    case_configs = [
        {
            'name': 'iPhone 14 Pro',
            'params': {
                'phone_length': 147.5,
                'phone_width': 71.5,
                'phone_height': 7.85,
                'case_thickness': 2.5,
                'inner_depth': 1.0
            }
        },
        {
            'name': 'Samsung Galaxy S23',
            'params': {
                'phone_length': 146.3,
                'phone_width': 70.9,
                'phone_height': 7.6,
                'case_thickness': 2.0,
                'inner_depth': 0.8
            }
        },
        {
            'name': '通用手机壳',
            'params': {
                'phone_length': 150.0,
                'phone_width': 75.0,
                'phone_height': 8.0,
                'case_thickness': 2.0,
                'inner_depth': 1.0
            }
        }
    ]
    
    for config in case_configs:
        print(f"生成{config['name']}...")
        mesh = generator.generate(**config['params'])
        
        filename = f"real_phone_case_{config['name'].replace(' ', '_')}.stl"
        mesh.export(filename)
        print(f"  ✓ 已保存到: {filename}")
        print(f"  ✓ 顶点数: {len(mesh.vertices)}, 面片数: {len(mesh.faces)}")
    
    print("\n所有手机壳生成完成！")


if __name__ == "__main__":
    main()
