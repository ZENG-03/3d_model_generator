#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
手机壳生成器测试脚本
"""

import sys
import os

# 添加当前目录到路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from phone_case import PhoneCaseGenerator
from complete_phone_case import CompletePhoneCaseGenerator


def test_simple_phone_case():
    """测试简单手机壳生成器"""
    print("测试简单手机壳生成器")
    print("-" * 30)
    
    generator = PhoneCaseGenerator()
    
    # 生成一个简单的手机壳
    mesh = generator.generate(
        phone_length=150.0,
        phone_width=75.0,
        phone_height=8.0,
        case_thickness=2.0
    )
    
    filename = "test_simple_phone_case.stl"
    mesh.export(filename)
    print(f"✓ 简单手机壳已保存到: {filename}")
    print(f"✓ 顶点数: {len(mesh.vertices)}, 面片数: {len(mesh.faces)}")


def test_complete_phone_case():
    """测试完整手机壳生成器"""
    print("\n测试完整手机壳生成器")
    print("-" * 30)
    
    generator = CompletePhoneCaseGenerator()
    
    # 生成一个完整的手机壳
    mesh = generator.generate(
        phone_length=150.0,
        phone_width=75.0,
        phone_height=8.0,
        case_thickness=2.0,
        border_height=3.0
    )
    
    filename = "test_complete_phone_case.stl"
    mesh.export(filename)
    print(f"✓ 完整手机壳已保存到: {filename}")
    print(f"✓ 顶点数: {len(mesh.vertices)}, 面片数: {len(mesh.faces)}")


def main():
    """主函数"""
    print("手机壳生成器测试")
    print("=" * 40)
    
    # 切换到手机壳生成器目录
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    # 测试简单手机壳
    test_simple_phone_case()
    
    # 测试完整手机壳
    test_complete_phone_case()
    
    print("\n测试完成！")
    print("生成的文件：")
    print("  - test_simple_phone_case.stl")
    print("  - test_complete_phone_case.stl")
    print("\n您可以在Blender中导入这些STL文件查看完整的手机壳模型。")


if __name__ == "__main__":
    main()
