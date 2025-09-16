#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试简单手机壳生成器 V2
"""

from simple_phone_case_v2 import SimplePhoneCaseV2


def main():
    """主函数"""
    print("测试简单手机壳生成器 V2")
    print("=" * 40)
    
    generator = SimplePhoneCaseV2()
    
    # 生成一个简单的手机壳
    print("生成标准手机壳...")
    mesh = generator.generate(
        phone_length=150.0,
        phone_width=75.0,
        phone_height=8.0,
        case_thickness=2.0,
        corner_radius=8.0
    )
    
    filename = "test_simple_phone_case_v2.stl"
    mesh.export(filename)
    print(f"✓ 手机壳已保存到: {filename}")
    print(f"✓ 顶点数: {len(mesh.vertices)}, 面片数: {len(mesh.faces)}")
    
    # 生成一个更小的手机壳用于测试
    print("\n生成小尺寸手机壳...")
    mesh = generator.generate(
        phone_length=120.0,
        phone_width=60.0,
        phone_height=6.0,
        case_thickness=1.5,
        corner_radius=6.0
    )
    
    filename = "test_small_phone_case_v2.stl"
    mesh.export(filename)
    print(f"✓ 小手机壳已保存到: {filename}")
    print(f"✓ 顶点数: {len(mesh.vertices)}, 面片数: {len(mesh.faces)}")
    
    print("\n测试完成！")
    print("生成的文件：")
    print("  - test_simple_phone_case_v2.stl")
    print("  - test_small_phone_case_v2.stl")
    print("\n这些文件应该生成标准的圆角矩形手机壳形状。")


if __name__ == "__main__":
    main()
