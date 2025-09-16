#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
齿轮生成示例脚本
演示如何使用参数化生成器创建不同类型的齿轮
"""

import sys
import os
from pathlib import Path

# 添加项目根目录到Python路径
sys.path.append(str(Path(__file__).parent.parent))

from models.gear import GearGenerator
from utils.stl_validator import STLValidator
from utils.mesh_repair import MeshRepair


def generate_standard_gear():
    """生成标准齿轮"""
    print("=== 生成标准齿轮 ===")
    
    # 创建齿轮生成器
    generator = GearGenerator()
    
    # 生成20齿齿轮
    mesh = generator.generate(
        teeth=20,
        diameter=50.0,
        thickness=10.0,
        pressure_angle=20.0,
        hole_diameter=10.0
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
    output_file = "examples/standard_gear.stl"
    mesh.export(output_file)
    print(f"齿轮已保存到: {output_file}")


def generate_custom_gears():
    """生成自定义齿轮系列"""
    print("\n=== 生成自定义齿轮系列 ===")
    
    # 定义不同的齿轮参数
    gear_configs = [
        {"name": "small_gear", "teeth": 12, "diameter": 30.0, "thickness": 8.0},
        {"name": "medium_gear", "teeth": 24, "diameter": 60.0, "thickness": 12.0},
        {"name": "large_gear", "teeth": 36, "diameter": 90.0, "thickness": 15.0},
        {"name": "thin_gear", "teeth": 16, "diameter": 40.0, "thickness": 5.0},
        {"name": "thick_gear", "teeth": 28, "diameter": 70.0, "thickness": 20.0}
    ]
    
    generator = GearGenerator()
    validator = STLValidator()
    repairer = MeshRepair()
    
    for config in gear_configs:
        print(f"\n生成 {config['name']}...")
        
        # 生成齿轮
        mesh = generator.generate(
            teeth=config['teeth'],
            diameter=config['diameter'],
            thickness=config['thickness'],
            pressure_angle=20.0,
            hole_diameter=config['diameter'] * 0.2  # 孔直径为齿轮直径的20%
        )
        
        # 校验
        issues = validator.validate_mesh(mesh)
        if issues:
            print(f"  发现 {len(issues)} 个问题，正在修复...")
            mesh = repairer.repair_mesh(mesh, issues)
        
        # 保存
        output_file = f"examples/{config['name']}.stl"
        mesh.export(output_file)
        print(f"  已保存到: {output_file}")


def generate_gear_pair():
    """生成齿轮对（啮合齿轮）"""
    print("\n=== 生成齿轮对 ===")
    
    generator = GearGenerator()
    validator = STLValidator()
    repairer = MeshRepair()
    
    # 定义齿轮对参数
    gear1_params = {"teeth": 20, "diameter": 50.0, "thickness": 10.0}
    gear2_params = {"teeth": 40, "diameter": 100.0, "thickness": 10.0}
    
    # 生成第一个齿轮
    print("生成驱动齿轮...")
    mesh1 = generator.generate(
        teeth=gear1_params["teeth"],
        diameter=gear1_params["diameter"],
        thickness=gear1_params["thickness"],
        pressure_angle=20.0,
        hole_diameter=10.0
    )
    
    # 校验和修复
    issues1 = validator.validate_mesh(mesh1)
    if issues1:
        mesh1 = repairer.repair_mesh(mesh1, issues1)
    
    mesh1.export("examples/drive_gear.stl")
    print("  驱动齿轮已保存")
    
    # 生成第二个齿轮
    print("生成从动齿轮...")
    mesh2 = generator.generate(
        teeth=gear2_params["teeth"],
        diameter=gear2_params["diameter"],
        thickness=gear2_params["thickness"],
        pressure_angle=20.0,
        hole_diameter=15.0
    )
    
    # 校验和修复
    issues2 = validator.validate_mesh(mesh2)
    if issues2:
        mesh2 = repairer.repair_mesh(mesh2, issues2)
    
    mesh2.export("examples/driven_gear.stl")
    print("  从动齿轮已保存")
    
    # 计算传动比
    ratio = gear2_params["teeth"] / gear1_params["teeth"]
    print(f"  传动比: 1:{ratio:.1f}")


def main():
    """主函数"""
    print("3D齿轮参数化生成工具 - 示例脚本")
    print("=" * 50)
    
    # 确保输出目录存在
    os.makedirs("examples", exist_ok=True)
    
    try:
        # 生成标准齿轮
        generate_standard_gear()
        
        # 生成自定义齿轮系列
        generate_custom_gears()
        
        # 生成齿轮对
        generate_gear_pair()
        
        print("\n" + "=" * 50)
        print("所有齿轮生成完成！")
        print("生成的文件位于 examples/ 目录中")
        
    except Exception as e:
        print(f"错误: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
