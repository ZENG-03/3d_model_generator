# 手机壳参数化生成器

## 概述

这个项目包含了一个完整的手机壳参数化生成工具，可以生成各种尺寸的手机壳3D模型。生成的STL文件可以直接用于3D打印。

## 文件结构

```
phone_case_generator/
├── phone_case.py              # 简单手机壳生成器
├── complete_phone_case.py     # 完整手机壳生成器（包含边框）
├── test_phone_case.py         # 测试脚本
└── README.md                  # 说明文档
```

## 功能特点

### 1. 简单手机壳生成器 (`phone_case.py`)
- 生成基本的手机壳外壳
- 支持自定义手机尺寸和外壳厚度
- 圆角设计，美观实用
- 适合快速原型制作

### 2. 完整手机壳生成器 (`complete_phone_case.py`)
- 包含主体外壳和边框
- 更真实的手机壳结构
- 支持更多参数配置
- 适合最终产品制作

## 使用方法

### 1. 运行测试脚本
```bash
python test_phone_case.py
```

### 2. 运行完整生成器
```bash
python complete_phone_case.py
```

### 3. 编程接口使用
```python
from phone_case import PhoneCaseGenerator
from complete_phone_case import CompletePhoneCaseGenerator

# 简单手机壳
generator = PhoneCaseGenerator()
mesh = generator.generate(
    phone_length=150.0,
    phone_width=75.0,
    phone_height=8.0,
    case_thickness=2.0
)
mesh.export("my_phone_case.stl")

# 完整手机壳
generator = CompletePhoneCaseGenerator()
mesh = generator.generate(
    phone_length=150.0,
    phone_width=75.0,
    phone_height=8.0,
    case_thickness=2.0,
    border_height=3.0
)
mesh.export("my_complete_phone_case.stl")
```

## 参数说明

### 基本参数
- `phone_length`: 手机长度 (mm)
- `phone_width`: 手机宽度 (mm)
- `phone_height`: 手机厚度 (mm)
- `case_thickness`: 外壳厚度 (mm)
- `corner_radius`: 圆角半径 (mm)

### 完整手机壳额外参数
- `border_height`: 边框高度 (mm)
- `camera_hole_radius`: 摄像头孔半径 (mm)
- `button_hole_radius`: 按钮孔半径 (mm)
- `speaker_hole_radius`: 扬声器孔半径 (mm)
- `usb_hole_width`: USB孔宽度 (mm)
- `usb_hole_height`: USB孔高度 (mm)

## 生成的文件

### 测试文件
- `test_simple_phone_case.stl` - 简单手机壳测试模型
- `test_complete_phone_case.stl` - 完整手机壳测试模型

### 预设模型
- `complete_phone_case_iPhone_14_Pro.stl` - iPhone 14 Pro手机壳
- `complete_phone_case_Samsung_Galaxy_S23.stl` - Samsung Galaxy S23手机壳
- `complete_phone_case_通用手机壳.stl` - 通用手机壳

## 在Blender中查看

1. **导入STL文件**：
   - 在Blender中，选择 File → Import → STL (.stl)
   - 选择生成的手机壳文件

2. **查看模型特征**：
   - 圆角矩形外壳
   - 合适的厚度和尺寸
   - 完整的网格结构

3. **调整视图**：
   - 使用鼠标滚轮缩放查看细节
   - 旋转视图查看3D形状
   - 切换到线框模式查看网格结构

## 技术特点

### 1. 圆角矩形生成
- 使用参数化方法生成圆角矩形轮廓
- 支持自定义圆角半径
- 平滑的几何过渡

### 2. 网格质量
- 所有面片都是三角形
- 正确的法向量方向
- 水密的网格结构

### 3. 参数化设计
- 完全可定制的尺寸参数
- 支持不同手机型号
- 易于扩展和修改

## 3D打印建议

### 1. 打印设置
- 层高：0.2mm
- 填充密度：20-30%
- 支撑：通常不需要
- 打印方向：平放打印

### 2. 材料选择
- PLA：适合原型制作
- PETG：更好的耐用性
- TPU：柔性和减震效果

### 3. 后处理
- 去除支撑材料
- 轻微打磨圆角
- 检查尺寸适配性

## 扩展功能

### 1. 添加孔洞
- 摄像头孔
- 按钮孔
- 扬声器孔
- USB接口孔

### 2. 纹理和图案
- 表面纹理
- 品牌标识
- 个性化图案

### 3. 材料优化
- 减重设计
- 加强筋结构
- 散热孔设计

## 注意事项

1. **尺寸精度**：确保手机尺寸参数准确
2. **打印测试**：建议先打印小尺寸测试
3. **材料收缩**：考虑打印材料的收缩率
4. **适配性**：不同手机型号可能需要微调

## 技术支持

如果遇到问题，请检查：
1. Python环境是否正确
2. 依赖包是否安装完整
3. 文件路径是否正确
4. 参数值是否合理

现在您可以在Blender中导入这些STL文件查看完整的手机壳模型！
