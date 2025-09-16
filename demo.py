#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
3D模型参数化生成工具 - 功能演示脚本
展示工具的所有主要功能
"""

import os
import sys
from pathlib import Path

# 添加项目路径
sys.path.append(str(Path(__file__).parent))

from models.gear import GearGenerator
from models.bracket import BracketGenerator
from utils.stl_validator import STLValidator
from utils.mesh_repair import MeshRepair


def print_header(title):
    """打印标题"""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)


def print_section(title):
    """打印章节标题"""
    print(f"\n--- {title} ---")


def demo_gear_generation():
    """演示齿轮生成功能"""
    print_header("齿轮参数化生成演示")
    
    generator = GearGenerator()
    
    # 演示不同参数的齿轮
    gear_configs = [
        {
            'name': '标准齿轮',
            'params': {'teeth': 20, 'diameter': 50, 'thickness': 10}
        },
        {
            'name': '大齿轮',
            'params': {'teeth': 40, 'diameter': 80, 'thickness': 15}
        },
        {
            'name': '小齿轮',
            'params': {'teeth': 12, 'diameter': 30, 'thickness': 8}
        },
        {
            'name': '薄齿轮',
            'params': {'teeth': 20, 'diameter': 50, 'thickness': 5}
        },
        {
            'name': '厚齿轮',
            'params': {'teeth': 20, 'diameter': 50, 'thickness': 20}
        }
    ]
    
    for config in gear_configs:
        print_section(f"生成{config['name']}")
        print(f"参数: {config['params']}")
        
        try:
            mesh = generator.generate(**config['params'])
            print(f"✓ 成功生成网格: {len(mesh.vertices)} 顶点, {len(mesh.faces)} 面片")
            
            # 保存文件
            filename = f"demo_{config['name'].replace(' ', '_')}.stl"
            mesh.export(filename)
            print(f"✓ 已保存到: {filename}")
            
        except Exception as e:
            print(f"✗ 生成失败: {e}")


def demo_bracket_generation():
    """演示支架生成功能"""
    print_header("支架参数化生成演示")
    
    generator = BracketGenerator()
    
    # 演示不同参数的支架
    bracket_configs = [
        {
            'name': '标准支架',
            'params': {'length': 100, 'width': 50, 'height': 30}
        },
        {
            'name': '大支架',
            'params': {'length': 150, 'width': 80, 'height': 40}
        },
        {
            'name': '小支架',
            'params': {'length': 60, 'width': 30, 'height': 20}
        },
        {
            'name': '薄支架',
            'params': {'length': 100, 'width': 50, 'height': 30, 'thickness': 2}
        },
        {
            'name': '厚支架',
            'params': {'length': 100, 'width': 50, 'height': 30, 'thickness': 10}
        }
    ]
    
    for config in bracket_configs:
        print_section(f"生成{config['name']}")
        print(f"参数: {config['params']}")
        
        try:
            mesh = generator.generate(**config['params'])
            print(f"✓ 成功生成网格: {len(mesh.vertices)} 顶点, {len(mesh.faces)} 面片")
            
            # 保存文件
            filename = f"demo_{config['name'].replace(' ', '_')}.stl"
            mesh.export(filename)
            print(f"✓ 已保存到: {filename}")
            
        except Exception as e:
            print(f"✗ 生成失败: {e}")


def demo_validation_and_repair():
    """演示校验和修复功能"""
    print_header("STL校验与修复演示")
    
    validator = STLValidator()
    repairer = MeshRepair()
    
    # 生成一个测试模型
    print_section("生成测试模型")
    generator = GearGenerator()
    mesh = generator.generate(teeth=20, diameter=50, thickness=10)
    print(f"生成测试齿轮: {len(mesh.vertices)} 顶点, {len(mesh.faces)} 面片")
    
    # 校验模型
    print_section("模型校验")
    issues = validator.validate_mesh(mesh)
    
    if issues:
        print(f"发现 {len(issues)} 个问题:")
        for i, issue in enumerate(issues, 1):
            print(f"  {i}. {issue['description']} (严重程度: {issue['severity']})")
        
        # 获取校验摘要
        summary = validator.get_validation_summary(issues)
        print(f"\n校验摘要:")
        print(f"  总问题数: {summary['total_issues']}")
        print(f"  错误: {summary['error']}")
        print(f"  警告: {summary['warning']}")
        print(f"  可修复: {summary['fixable']}")
        print(f"  不可修复: {summary['unfixable']}")
        
        # 修复模型
        print_section("模型修复")
        print("正在修复模型...")
        repaired_mesh = repairer.repair_mesh(mesh, issues)
        
        # 获取修复报告
        report = repairer.get_repair_report(mesh, repaired_mesh)
        print(f"修复报告:")
        print(f"  原始顶点数: {report['original_vertices']}")
        print(f"  修复后顶点数: {report['repaired_vertices']}")
        print(f"  原始面片数: {report['original_faces']}")
        print(f"  修复后面片数: {report['repaired_faces']}")
        print(f"  移除顶点数: {report['vertices_removed']}")
        print(f"  移除面片数: {report['faces_removed']}")
        
        # 保存修复后的模型
        repaired_mesh.export("demo_repaired_gear.stl")
        print("✓ 修复后的模型已保存到: demo_repaired_gear.stl")
        
    else:
        print("✓ 模型校验通过，无问题发现")


def demo_advanced_features():
    """演示高级功能"""
    print_header("高级功能演示")
    
    # 演示齿轮对生成
    print_section("齿轮对生成")
    generator = GearGenerator()
    
    # 生成驱动齿轮
    drive_gear = generator.generate(teeth=20, diameter=50, thickness=10)
    drive_gear.export("demo_drive_gear.stl")
    print("✓ 驱动齿轮已生成")
    
    # 生成从动齿轮（2:1传动比）
    driven_gear = generator.generate(teeth=40, diameter=100, thickness=10)
    driven_gear.export("demo_driven_gear.stl")
    print("✓ 从动齿轮已生成")
    
    ratio = 40 / 20
    print(f"✓ 传动比: 1:{ratio:.1f}")
    
    # 演示支架系列生成
    print_section("支架系列生成")
    bracket_gen = BracketGenerator()
    
    sizes = ['small', 'medium', 'large']
    for size in sizes:
        if size == 'small':
            params = {'length': 60, 'width': 30, 'height': 20}
        elif size == 'medium':
            params = {'length': 100, 'width': 50, 'height': 30}
        else:
            params = {'length': 150, 'width': 80, 'height': 40}
        
        mesh = bracket_gen.generate(**params)
        filename = f"demo_{size}_bracket.stl"
        mesh.export(filename)
        print(f"✓ {size}支架已生成: {filename}")


def main():
    """主函数"""
    print("3D模型参数化生成工具 - 完整功能演示")
    print("=" * 60)
    
    # 确保输出目录存在
    os.makedirs("demo_output", exist_ok=True)
    os.chdir("demo_output")
    
    try:
        # 演示各个功能模块
        demo_gear_generation()
        demo_bracket_generation()
        demo_validation_and_repair()
        demo_advanced_features()
        
        print_header("演示完成")
        print("所有演示文件已保存到 demo_output/ 目录")
        print("\n生成的文件包括:")
        
        # 列出生成的文件
        for file in os.listdir("."):
            if file.endswith(".stl"):
                print(f"  - {file}")
        
        print("\n您可以使用3D查看器（如MeshLab、Blender等）打开这些STL文件查看模型")
        
    except Exception as e:
        print(f"演示过程中出现错误: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()

