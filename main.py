#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
3D模型参数化生成工具主程序
支持齿轮和支架的自动生成，具备STL文件校验与修复功能
"""

import click
import yaml
import os
import sys
from pathlib import Path

# 添加项目根目录到Python路径
sys.path.append(str(Path(__file__).parent))

from models.gear import GearGenerator
from models.bracket import BracketGenerator
from utils.stl_validator import STLValidator
from utils.mesh_repair import MeshRepair


@click.group()
def cli():
    """3D模型参数化生成工具"""
    pass


@cli.command()
@click.option('--teeth', default=20, help='齿轮齿数')
@click.option('--diameter', default=50.0, help='齿轮直径(mm)')
@click.option('--thickness', default=10.0, help='齿轮厚度(mm)')
@click.option('--pressure-angle', default=20.0, help='压力角(度)')
@click.option('--hole-diameter', default=10.0, help='中心孔直径(mm)')
@click.option('--output', default='gear.stl', help='输出文件名')
@click.option('--validate/--no-validate', default=True, help='是否进行STL校验')
@click.option('--repair/--no-repair', default=True, help='是否自动修复模型')
def gear(teeth, diameter, thickness, pressure_angle, hole_diameter, output, validate, repair):
    """生成参数化齿轮模型"""
    try:
        click.echo(f"正在生成齿轮模型...")
        click.echo(f"参数: 齿数={teeth}, 直径={diameter}mm, 厚度={thickness}mm")
        
        # 创建齿轮生成器
        generator = GearGenerator()
        
        # 生成齿轮模型
        mesh = generator.generate(
            teeth=teeth,
            diameter=diameter,
            thickness=thickness,
            pressure_angle=pressure_angle,
            hole_diameter=hole_diameter
        )
        
        # STL校验和修复
        if validate or repair:
            validator = STLValidator()
            repairer = MeshRepair()
            
            # 校验模型
            if validate:
                issues = validator.validate_mesh(mesh)
                if issues:
                    click.echo(f"发现 {len(issues)} 个问题:")
                    for issue in issues:
                        click.echo(f"  - {issue}")
                    
                    if repair:
                        click.echo("正在修复模型...")
                        mesh = repairer.repair_mesh(mesh, issues)
                        click.echo("模型修复完成")
                else:
                    click.echo("模型校验通过，无问题发现")
        
        # 保存STL文件
        mesh.export(output)
        click.echo(f"齿轮模型已保存到: {output}")
        
    except Exception as e:
        click.echo(f"错误: {str(e)}", err=True)
        sys.exit(1)


@cli.command()
@click.option('--length', default=100.0, help='支架长度(mm)')
@click.option('--width', default=50.0, help='支架宽度(mm)')
@click.option('--height', default=30.0, help='支架高度(mm)')
@click.option('--thickness', default=5.0, help='壁厚(mm)')
@click.option('--hole-diameter', default=8.0, help='安装孔直径(mm)')
@click.option('--holes', default=4, help='安装孔数量')
@click.option('--output', default='bracket.stl', help='输出文件名')
@click.option('--validate/--no-validate', default=True, help='是否进行STL校验')
@click.option('--repair/--no-repair', default=True, help='是否自动修复模型')
def bracket(length, width, height, thickness, hole_diameter, holes, output, validate, repair):
    """生成参数化支架模型"""
    try:
        click.echo(f"正在生成支架模型...")
        click.echo(f"参数: 长={length}mm, 宽={width}mm, 高={height}mm")
        
        # 创建支架生成器
        generator = BracketGenerator()
        
        # 生成支架模型
        mesh = generator.generate(
            length=length,
            width=width,
            height=height,
            thickness=thickness,
            hole_diameter=hole_diameter,
            holes=holes
        )
        
        # STL校验和修复
        if validate or repair:
            validator = STLValidator()
            repairer = MeshRepair()
            
            # 校验模型
            if validate:
                issues = validator.validate_mesh(mesh)
                if issues:
                    click.echo(f"发现 {len(issues)} 个问题:")
                    for issue in issues:
                        click.echo(f"  - {issue}")
                    
                    if repair:
                        click.echo("正在修复模型...")
                        mesh = repairer.repair_mesh(mesh, issues)
                        click.echo("模型修复完成")
                else:
                    click.echo("模型校验通过，无问题发现")
        
        # 保存STL文件
        mesh.export(output)
        click.echo(f"支架模型已保存到: {output}")
        
    except Exception as e:
        click.echo(f"错误: {str(e)}", err=True)
        sys.exit(1)


@cli.command()
@click.option('--file', required=True, help='配置文件路径')
def config(file):
    """从配置文件生成模型"""
    try:
        if not os.path.exists(file):
            click.echo(f"配置文件不存在: {file}", err=True)
            sys.exit(1)
        
        with open(file, 'r', encoding='utf-8') as f:
            config_data = yaml.safe_load(f)
        
        model_type = config_data.get('type')
        output = config_data.get('output', f'{model_type}.stl')
        validate = config_data.get('validate', True)
        repair = config_data.get('repair', True)
        
        if model_type == 'gear':
            # 生成齿轮
            gear_params = config_data.get('parameters', {})
            click.echo(f"正在生成齿轮模型...")
            click.echo(f"参数: {gear_params}")
            
            # 创建齿轮生成器
            generator = GearGenerator()
            
            # 生成齿轮模型
            mesh = generator.generate(**gear_params)
            
            # STL校验和修复
            if validate or repair:
                validator = STLValidator()
                repairer = MeshRepair()
                
                # 校验模型
                if validate:
                    issues = validator.validate_mesh(mesh)
                    if issues:
                        click.echo(f"发现 {len(issues)} 个问题:")
                        for issue in issues:
                            click.echo(f"  - {issue}")
                        
                        if repair:
                            click.echo("正在修复模型...")
                            mesh = repairer.repair_mesh(mesh, issues)
                            click.echo("模型修复完成")
                    else:
                        click.echo("模型校验通过，无问题发现")
            
            # 保存STL文件
            mesh.export(output)
            click.echo(f"齿轮模型已保存到: {output}")
            
        elif model_type == 'bracket':
            # 生成支架
            bracket_params = config_data.get('parameters', {})
            click.echo(f"正在生成支架模型...")
            click.echo(f"参数: {bracket_params}")
            
            # 创建支架生成器
            generator = BracketGenerator()
            
            # 生成支架模型
            mesh = generator.generate(**bracket_params)
            
            # STL校验和修复
            if validate or repair:
                validator = STLValidator()
                repairer = MeshRepair()
                
                # 校验模型
                if validate:
                    issues = validator.validate_mesh(mesh)
                    if issues:
                        click.echo(f"发现 {len(issues)} 个问题:")
                        for issue in issues:
                            click.echo(f"  - {issue}")
                        
                        if repair:
                            click.echo("正在修复模型...")
                            mesh = repairer.repair_mesh(mesh, issues)
                            click.echo("模型修复完成")
                    else:
                        click.echo("模型校验通过，无问题发现")
            
            # 保存STL文件
            mesh.export(output)
            click.echo(f"支架模型已保存到: {output}")
            
        else:
            click.echo(f"不支持的模型类型: {model_type}", err=True)
            sys.exit(1)
            
    except Exception as e:
        click.echo(f"错误: {str(e)}", err=True)
        sys.exit(1)


if __name__ == '__main__':
    cli()
