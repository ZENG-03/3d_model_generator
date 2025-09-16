#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
支架生成示例脚本
演示如何使用参数化生成器创建不同类型的支架
"""

import sys
import os
from pathlib import Path

# 添加项目根目录到Python路径
sys.path.append(str(Path(__file__).parent.parent))

from models.bracket import BracketGenerator
from utils.stl_validator import STLValidator
from utils.mesh_repair import MeshRepair


def generate_standard_bracket():
    """生成标准支架"""
    print("=== 生成标准支架 ===")
    
    # 创建支架生成器
    generator = BracketGenerator()
    
    # 生成标准支架
    mesh = generator.generate(
        length=100.0,
        width=50.0,
        height=30.0,
        thickness=5.0,
        hole_diameter=8.0,
        holes=4,
        corner_radius=5.0,
        reinforcement=True
    )
    
    # 校验和修复
    validator = STLValidator()
    repairer = MeshRepair()
    
    issues = validator.validate_mesh(mesh)
    if issues:
        print(f"发现 {len(issues)} 个问题:")
        for issue in issues:
            print(f"  - {issue['description']}")
        
        print("正在修复模型...")
        mesh = repairer.repair_mesh(mesh, issues)
        print("模型修复完成")
    else:
        print("模型校验通过，无问题发现")
    
    # 保存STL文件
    output_file = "examples/standard_bracket.stl"
    mesh.export(output_file)
    print(f"支架已保存到: {output_file}")


def generate_bracket_series():
    """生成支架系列"""
    print("\n=== 生成支架系列 ===")
    
    # 定义不同的支架配置
    bracket_configs = [
        {
            "name": "small_bracket",
            "params": {"length": 60.0, "width": 30.0, "height": 20.0, "thickness": 3.0, "holes": 2}
        },
        {
            "name": "medium_bracket", 
            "params": {"length": 120.0, "width": 60.0, "height": 40.0, "thickness": 6.0, "holes": 4}
        },
        {
            "name": "large_bracket",
            "params": {"length": 200.0, "width": 100.0, "height": 50.0, "thickness": 8.0, "holes": 6}
        },
        {
            "name": "thin_bracket",
            "params": {"length": 80.0, "width": 40.0, "height": 15.0, "thickness": 2.0, "holes": 3}
        },
        {
            "name": "thick_bracket",
            "params": {"length": 150.0, "width": 75.0, "height": 60.0, "thickness": 10.0, "holes": 5}
        }
    ]
    
    generator = BracketGenerator()
    validator = STLValidator()
    repairer = MeshRepair()
    
    for config in bracket_configs:
        print(f"\n生成 {config['name']}...")
        
        # 设置默认参数
        params = {
            "hole_diameter": 8.0,
            "corner_radius": 5.0,
            "reinforcement": True
        }
        params.update(config["params"])
        
        # 生成支架
        mesh = generator.generate(**params)
        
        # 校验
        issues = validator.validate_mesh(mesh)
        if issues:
            print(f"  发现 {len(issues)} 个问题，正在修复...")
            mesh = repairer.repair_mesh(mesh, issues)
        
        # 保存
        output_file = f"examples/{config['name']}.stl"
        mesh.export(output_file)
        print(f"  已保存到: {output_file}")


def generate_specialized_brackets():
    """生成专用支架"""
    print("\n=== 生成专用支架 ===")
    
    generator = BracketGenerator()
    validator = STLValidator()
    repairer = MeshRepair()
    
    # 1. 角支架
    print("生成角支架...")
    corner_bracket = generator.generate(
        length=80.0,
        width=80.0,
        height=40.0,
        thickness=6.0,
        hole_diameter=10.0,
        holes=3,
        corner_radius=8.0,
        reinforcement=True
    )
    
    issues = validator.validate_mesh(corner_bracket)
    if issues:
        corner_bracket = repairer.repair_mesh(corner_bracket, issues)
    
    corner_bracket.export("examples/corner_bracket.stl")
    print("  角支架已保存")
    
    # 2. 长条支架
    print("生成长条支架...")
    long_bracket = generator.generate(
        length=300.0,
        width=25.0,
        height=20.0,
        thickness=4.0,
        hole_diameter=6.0,
        holes=8,
        corner_radius=3.0,
        reinforcement=True
    )
    
    issues = validator.validate_mesh(long_bracket)
    if issues:
        long_bracket = repairer.repair_mesh(long_bracket, issues)
    
    long_bracket.export("examples/long_bracket.stl")
    print("  长条支架已保存")
    
    # 3. 重型支架
    print("生成重型支架...")
    heavy_bracket = generator.generate(
        length=150.0,
        width=80.0,
        height=80.0,
        thickness=12.0,
        hole_diameter=15.0,
        holes=4,
        corner_radius=10.0,
        reinforcement=True
    )
    
    issues = validator.validate_mesh(heavy_bracket)
    if issues:
        heavy_bracket = repairer.repair_mesh(heavy_bracket, issues)
    
    heavy_bracket.export("examples/heavy_bracket.stl")
    print("  重型支架已保存")


def generate_bracket_without_holes():
    """生成无孔支架"""
    print("\n=== 生成无孔支架 ===")
    
    generator = BracketGenerator()
    validator = STLValidator()
    repairer = MeshRepair()
    
    # 生成无安装孔的支架
    mesh = generator.generate(
        length=100.0,
        width=50.0,
        height=30.0,
        thickness=5.0,
        hole_diameter=0.0,  # 无孔
        holes=0,
        corner_radius=5.0,
        reinforcement=True
    )
    
    # 校验和修复
    issues = validator.validate_mesh(mesh)
    if issues:
        print(f"发现 {len(issues)} 个问题，正在修复...")
        mesh = repairer.repair_mesh(mesh, issues)
    
    # 保存
    mesh.export("examples/bracket_no_holes.stl")
    print("无孔支架已保存")


def main():
    """主函数"""
    print("3D支架参数化生成工具 - 示例脚本")
    print("=" * 50)
    
    # 确保输出目录存在
    os.makedirs("examples", exist_ok=True)
    
    try:
        # 生成标准支架
        generate_standard_bracket()
        
        # 生成支架系列
        generate_bracket_series()
        
        # 生成专用支架
        generate_specialized_brackets()
        
        # 生成无孔支架
        generate_bracket_without_holes()
        
        print("\n" + "=" * 50)
        print("所有支架生成完成！")
        print("生成的文件位于 examples/ 目录中")
        
    except Exception as e:
        print(f"错误: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
