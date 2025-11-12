#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
NCM转MP3转换器启动脚本
"""

import sys
import os

# 添加当前目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from ncm_to_mp3_converter import main
    if __name__ == "__main__":
        main()
except ImportError as e:
    print(f"导入模块失败: {e}")
    print("请确保已安装所有依赖项:")
    print("pip install -r requirements.txt")
    input("按回车键退出...")
except Exception as e:
    print(f"程序运行出错: {e}")
    input("按回车键退出...")