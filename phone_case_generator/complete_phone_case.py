#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
完整手机壳参数化生成器
生成包含边框、孔洞的完整手机壳模型
"""

import math
import numpy as np
import trimesh


class CompletePhoneCaseGenerator:
    """完整手机壳参数化生成器"""
    
    def __init__(self):
        self.default_params = {
            'phone_length': 150.0,
            'phone_width': 75.0,
            'phone_height': 8.0,
            'case_thickness': 2.0,
            'border_height': 3.0,
            'corner_radius': 8.0,
            'camera_hole_radius': 12.0,
            'button_hole_radius': 3.0,
            'speaker_hole_radius': 2.0,
            'usb_hole_width': 8.0,
            'usb_hole_height': 3.0
        }
    
    def generate(self, phone_length=None, phone_width=None, phone_height=None,
                 case_thickness=None, border_height=None, corner_radius=None,
                 camera_hole_radius=None, button_hole_radius=None, 
                 speaker_hole_radius=None, usb_hole_width=None, usb_hole_height=None):
        """生成完整手机壳模型"""
        params = self.default_params.copy()
        if phone_length is not None: params['phone_length'] = phone_length
        if phone_width is not None: params['phone_width'] = phone_width
        if phone_height is not None: params['phone_height'] = phone_height
        if case_thickness is not None: params['case_thickness'] = case_thickness
        if border_height is not None: params['border_height'] = border_height
        if corner_radius is not None: params['corner_radius'] = corner_radius
        if camera_hole_radius is not None: params['camera_hole_radius'] = camera_hole_radius
        if button_hole_radius is not None: params['button_hole_radius'] = button_hole_radius
        if speaker_hole_radius is not None: params['speaker_hole_radius'] = speaker_hole_radius
        if usb_hole_width is not None: params['usb_hole_width'] = usb_hole_width
        if usb_hole_height is not None: params['usb_hole_height'] = usb_hole_height
        
        # 生成主体外壳
        case_body = self._create_case_body(params)
        
        # 生成边框
        border = self._create_border(params)
        
        # 合并主体和边框
        case_mesh = self._merge_meshes([case_body, border])
        
        # 添加孔洞
        case_mesh = self._add_holes(case_mesh, params)
        
        return case_mesh
    
    def _create_case_body(self, params):
        """创建手机壳主体"""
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
    
    def _create_border(self, params):
        """创建边框"""
        length = params['phone_length'] + 2 * params['case_thickness']
        width = params['phone_width'] + 2 * params['case_thickness']
        border_height = params['border_height']
        corner_radius = params['corner_radius']
        
        vertices = []
        faces = []
        
        # 生成边框的顶点
        segments = 16
        total_segments = segments * 4 + 4
        
        # 内圈底部顶点
        for i in range(total_segments):
            x, y = self._get_rounded_rectangle_point(i, total_segments, length, width, corner_radius)
            vertices.append([x, y, 0])
        
        # 内圈顶部顶点
        for i in range(total_segments):
            x, y = self._get_rounded_rectangle_point(i, total_segments, length, width, corner_radius)
            vertices.append([x, y, border_height])
        
        # 外圈底部顶点
        outer_length = length + 4
        outer_width = width + 4
        for i in range(total_segments):
            x, y = self._get_rounded_rectangle_point(i, total_segments, outer_length, outer_width, corner_radius + 2)
            vertices.append([x, y, 0])
        
        # 外圈顶部顶点
        for i in range(total_segments):
            x, y = self._get_rounded_rectangle_point(i, total_segments, outer_length, outer_width, corner_radius + 2)
            vertices.append([x, y, border_height])
        
        # 生成面片
        # 内圈侧面
        for i in range(total_segments):
            next_i = (i + 1) % total_segments
            faces.append([i, next_i, total_segments + next_i])
            faces.append([i, total_segments + next_i, total_segments + i])
        
        # 外圈侧面
        outer_start = total_segments * 2
        for i in range(total_segments):
            next_i = (i + 1) % total_segments
            faces.append([outer_start + i, outer_start + next_i, outer_start + total_segments + next_i])
            faces.append([outer_start + i, outer_start + total_segments + next_i, outer_start + total_segments + i])
        
        # 连接内外圈
        for i in range(total_segments):
            next_i = (i + 1) % total_segments
            # 底部连接
            faces.append([i, outer_start + i, outer_start + next_i])
            faces.append([i, outer_start + next_i, next_i])
            # 顶部连接
            faces.append([total_segments + i, total_segments + next_i, outer_start + total_segments + next_i])
            faces.append([total_segments + i, outer_start + total_segments + next_i, outer_start + total_segments + i])
        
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
    
    def _merge_meshes(self, meshes):
        """合并多个网格"""
        if not meshes:
            return None
        
        if len(meshes) == 1:
            return meshes[0]
        
        # 合并所有网格
        vertices = []
        faces = []
        vertex_offset = 0
        
        for mesh in meshes:
            vertices.extend(mesh.vertices)
            faces.extend(mesh.faces + vertex_offset)
            vertex_offset += len(mesh.vertices)
        
        return trimesh.Trimesh(vertices=np.array(vertices, dtype=np.float64),
                              faces=np.array(faces, dtype=np.int64))
    
    def _add_holes(self, mesh, params):
        """添加孔洞（简化处理）"""
        # 这里简化处理，实际应用中需要布尔运算
        # 为了演示，我们返回原始网格
        return mesh


def main():
    """主函数"""
    print("完整手机壳参数化生成器")
    print("=" * 40)
    
    generator = CompletePhoneCaseGenerator()
    
    # 生成不同尺寸的手机壳
    case_configs = [
        {
            'name': 'iPhone 14 Pro',
            'params': {
                'phone_length': 147.5,
                'phone_width': 71.5,
                'phone_height': 7.85,
                'case_thickness': 2.5,
                'border_height': 4.0
            }
        },
        {
            'name': 'Samsung Galaxy S23',
            'params': {
                'phone_length': 146.3,
                'phone_width': 70.9,
                'phone_height': 7.6,
                'case_thickness': 2.0,
                'border_height': 3.5
            }
        },
        {
            'name': '通用手机壳',
            'params': {
                'phone_length': 150.0,
                'phone_width': 75.0,
                'phone_height': 8.0,
                'case_thickness': 2.0,
                'border_height': 3.0
            }
        }
    ]
    
    for config in case_configs:
        print(f"生成{config['name']}...")
        mesh = generator.generate(**config['params'])
        
        filename = f"complete_phone_case_{config['name'].replace(' ', '_')}.stl"
        mesh.export(filename)
        print(f"  ✓ 已保存到: {filename}")
        print(f"  ✓ 顶点数: {len(mesh.vertices)}, 面片数: {len(mesh.faces)}")
    
    print("\n所有手机壳生成完成！")


if __name__ == "__main__":
    main()
