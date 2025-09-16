# 3D模型参数化生成工具

一个功能强大的Python工具，用于参数化生成3D模型，特别适用于齿轮和支架的自动生成。该工具集成了STL文件校验与修复功能，确保生成的模型可直接用于3D打印。

## 功能特性

### 🎯 参数化建模
- **齿轮生成器**: 支持自定义齿数、直径、厚度、压力角等参数
- **支架生成器**: 支持多种尺寸和安装孔配置的支架生成
- **SolidPython集成**: 使用SolidPython进行精确的几何建模

### 🔍 STL文件校验
- **流形性检查**: 检测非流形边和顶点
- **水密性验证**: 确保模型无孔洞和边界边
- **法向量一致性**: 检查面片法向量方向
- **3D打印适用性**: 检查壁厚、悬垂角度、特征尺寸

### 🔧 自动修复功能
- **孔洞填充**: 自动填充模型中的孔洞
- **重复面移除**: 清理重复的面片
- **法向量修复**: 修正不一致的法向量
- **退化面清理**: 移除面积为零的面片
- **顶点合并**: 合并重复的顶点

### 🖥️ 用户友好界面
- **命令行工具**: 简洁的命令行参数输入
- **配置文件支持**: YAML格式的配置文件
- **详细反馈**: 清晰的操作反馈和错误提示

## 安装要求

### 系统要求
- Python 3.7+
- Windows/Linux/macOS

### 依赖包
```bash
pip install -r requirements.txt
```

### 主要依赖
- `trimesh`: 3D网格处理
- `numpy`: 数值计算
- `scipy`: 科学计算
- `solidpython`: 参数化建模
- `click`: 命令行界面
- `pyyaml`: 配置文件解析

## 快速开始

### 1. 生成齿轮

#### 命令行方式
```bash
# 生成标准齿轮
python main.py gear --teeth 20 --diameter 50 --thickness 10 --output gear.stl

# 生成自定义齿轮
python main.py gear --teeth 30 --diameter 75 --thickness 15 --pressure-angle 25 --hole-diameter 12
```

#### 配置文件方式
```bash
# 使用配置文件生成齿轮
python main.py config --file config/gear_example.yaml
```

### 2. 生成支架

#### 命令行方式
```bash
# 生成标准支架
python main.py bracket --length 100 --width 50 --height 30 --output bracket.stl

# 生成自定义支架
python main.py bracket --length 150 --width 80 --height 40 --holes 6 --hole-diameter 10
```

#### 配置文件方式
```bash
# 使用配置文件生成支架
python main.py config --file config/bracket_example.yaml
```

### 3. 运行示例脚本
```bash
# 生成齿轮示例
python examples/generate_gear.py

# 生成支架示例
python examples/generate_bracket.py
```

## 配置文件格式

### 齿轮配置文件示例
```yaml
type: gear
output: "gear_20t.stl"
validate: true
repair: true

parameters:
  teeth: 20
  diameter: 50.0
  thickness: 10.0
  pressure_angle: 20.0
  hole_diameter: 10.0
  clearance: 0.25
  backlash: 0.1
```

### 支架配置文件示例
```yaml
type: bracket
output: "bracket_100x50.stl"
validate: true
repair: true

parameters:
  length: 100.0
  width: 50.0
  height: 30.0
  thickness: 5.0
  hole_diameter: 8.0
  holes: 4
  corner_radius: 5.0
  reinforcement: true
```

## 参数说明

### 齿轮参数
- `teeth`: 齿数 (默认: 20)
- `diameter`: 齿轮直径(mm) (默认: 50.0)
- `thickness`: 齿轮厚度(mm) (默认: 10.0)
- `pressure_angle`: 压力角(度) (默认: 20.0)
- `hole_diameter`: 中心孔直径(mm) (默认: 10.0)
- `clearance`: 齿顶间隙(mm) (默认: 0.25)
- `backlash`: 齿侧间隙(mm) (默认: 0.1)

### 支架参数
- `length`: 支架长度(mm) (默认: 100.0)
- `width`: 支架宽度(mm) (默认: 50.0)
- `height`: 支架高度(mm) (默认: 30.0)
- `thickness`: 壁厚(mm) (默认: 5.0)
- `hole_diameter`: 安装孔直径(mm) (默认: 8.0)
- `holes`: 安装孔数量 (默认: 4)
- `corner_radius`: 圆角半径(mm) (默认: 5.0)
- `reinforcement`: 是否添加加强筋 (默认: true)

## 校验和修复

### 校验功能
工具会自动检查以下问题：
- ✅ 流形性（非流形边/顶点）
- ✅ 水密性（边界边/孔洞）
- ✅ 法向量一致性
- ✅ 退化面片
- ✅ 重复面片
- ✅ 壁厚检查
- ✅ 悬垂角度检查
- ✅ 特征尺寸检查

### 修复功能
自动修复以下问题：
- 🔧 填充孔洞
- 🔧 移除重复面片
- 🔧 修复法向量
- 🔧 移除退化面片
- 🔧 合并重复顶点
- 🔧 平滑处理（可选）

## 项目结构

```
3d_model_generator/
├── main.py                 # 主程序入口
├── requirements.txt        # 依赖包列表
├── README.md              # 项目说明
├── config/                # 配置文件目录
│   ├── gear_example.yaml  # 齿轮配置示例
│   └── bracket_example.yaml # 支架配置示例
├── models/                # 模型生成器
│   ├── gear.py           # 齿轮生成器
│   └── bracket.py        # 支架生成器
├── utils/                 # 工具模块
│   ├── stl_validator.py  # STL校验器
│   └── mesh_repair.py    # 网格修复器
└── examples/              # 示例脚本
    ├── generate_gear.py  # 齿轮生成示例
    └── generate_bracket.py # 支架生成示例
```

## 使用示例

### 生成齿轮对
```python
from models.gear import GearGenerator
from utils.stl_validator import STLValidator
from utils.mesh_repair import MeshRepair

# 创建生成器
generator = GearGenerator()
validator = STLValidator()
repairer = MeshRepair()

# 生成驱动齿轮
drive_gear = generator.generate(
    teeth=20,
    diameter=50.0,
    thickness=10.0
)

# 校验和修复
issues = validator.validate_mesh(drive_gear)
if issues:
    drive_gear = repairer.repair_mesh(drive_gear, issues)

# 保存
drive_gear.export("drive_gear.stl")
```

### 批量生成支架
```python
from models.bracket import BracketGenerator

generator = BracketGenerator()

# 定义不同尺寸的支架
sizes = [
    {"length": 60, "width": 30, "height": 20},
    {"length": 100, "width": 50, "height": 30},
    {"length": 150, "width": 75, "height": 40}
]

for i, size in enumerate(sizes):
    bracket = generator.generate(**size)
    bracket.export(f"bracket_{i+1}.stl")
```

## 高级功能

### 自定义校验规则
```python
from utils.stl_validator import STLValidator

validator = STLValidator()
validator.validation_rules['min_thickness'] = 1.0  # 设置最小壁厚
validator.validation_rules['max_overhang'] = 60.0  # 设置最大悬垂角度
```

### 自定义修复选项
```python
from utils.mesh_repair import MeshRepair

repairer = MeshRepair()
repairer.repair_options['smooth'] = True  # 启用平滑处理
repairer.repair_options['tolerance'] = 1e-5  # 设置容差
```

## 故障排除

### 常见问题

1. **模型生成失败**
   - 检查参数是否合理
   - 确保所有必需参数都已提供

2. **校验发现问题**
   - 查看问题描述和严重程度
   - 启用自动修复功能

3. **STL文件无法打开**
   - 检查文件路径和权限
   - 验证STL文件格式

### 调试模式
```bash
# 启用详细输出
python main.py gear --teeth 20 --diameter 50 --verbose
```

## 贡献指南

欢迎提交问题报告和功能请求！

### 开发环境设置
```bash
git clone <repository-url>
cd 3d_model_generator
pip install -r requirements.txt
```

### 代码规范
- 遵循PEP 8代码风格
- 添加适当的文档字符串
- 编写单元测试

## 许可证

本项目采用MIT许可证。详见LICENSE文件。

## 更新日志

### v1.0.0
- ✅ 基础齿轮生成功能
- ✅ 基础支架生成功能
- ✅ STL文件校验
- ✅ 自动修复功能
- ✅ 命令行界面
- ✅ 配置文件支持

## 联系方式

如有问题或建议，请通过以下方式联系：
- 提交GitHub Issue
- 发送邮件至项目维护者

---

**注意**: 本工具生成的模型经过校验和修复，但仍建议在使用前在切片软件中进行最终检查。
