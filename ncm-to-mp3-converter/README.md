# NCM转MP3转换器

NCM转MP3转换器是一个用于将网易云音乐加密文件（NCM格式）转换为MP3格式的工具。

## 功能特性

- 支持单个NCM文件转换
- 支持批量NCM文件转换
- GUI图形界面，操作简便
- 支持选择单个文件或整个文件夹
- 显示转换进度

## 系统要求

- Python 3.6 或更高版本
- Windows, macOS 或 Linux 操作系统

## 安装

1. 克隆或下载此仓库：
   ```bash
   git clone https://github.com/yourusername/ncm-to-mp3-converter.git
   ```

2. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```

## 使用方法

1. 运行转换器：
   ```bash
   python ncm_to_mp3_converter.py
   ```

2. 在图形界面中：
   - 点击"选择NCM文件"按钮选择单个或多个NCM文件
   - 或点击"选择NCM文件夹"按钮选择包含NCM文件的文件夹
   - 设置输出路径
   - 点击"批量转换"按钮开始转换

## 依赖库

- `ncmdump`: 用于解密NCM文件
- `tkinter`: 用于GUI界面（Python标准库）

## 文件结构

```
ncm_to_mp3_converter.py    # 主程序文件
requirements.txt          # 依赖列表
README.md                # 项目说明
LICENSE                  # 许可证
DISCLAIMER.md            # 免责声明
```

## 注意事项

- 请确保您有权转换这些音乐文件
- 转换的音乐文件仅供个人使用
- 请遵守相关版权法律法规

## 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件。