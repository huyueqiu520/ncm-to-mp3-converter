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

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件
```

##免责声明 (Disclaimer)

## 版权声明

本软件（NCM转MP3转换器）仅供个人学习和研究使用。使用本软件转换的音乐文件，其版权仍归原版权方所有。

## 使用限制

1. **个人使用**: 本软件仅适用于个人非商业用途，不得用于任何商业目的。
2. **版权尊重**: 请确保您有权转换相关的音乐文件，并且仅将转换后的文件用于个人合法用途。
3. **法律合规**: 使用本软件时，请遵守您所在国家或地区的相关版权法律法规。

## 责任限制

1. **版权责任**: 使用本软件进行的任何转换行为，其版权责任由使用者自行承担。
2. **技术风险**: 软件可能因版本更新或其他原因导致转换失败，开发者不承担相关责任。
3. **数据安全**: 使用者应对待转换的文件负责，开发者不承担因使用本软件导致的任何数据损失或安全问题。

## 免责条款

1. 本软件按"现状"提供，不提供任何形式的保证。
2. 开发者不保证软件的功能完全满足您的需求。
3. 在任何情况下，开发者不对因使用或无法使用本软件而产生的任何损失承担责任。

## 合法使用

请合理使用本软件，尊重音乐作品的版权，仅在合法合规的前提下使用本软件。若您的使用行为侵犯了他人权益，后果由您自行承担。

## 联系方式

如对本软件有疑问或建议，请通过GitHub项目页面联系开发者。

---

## Copyright Notice

This software (NCM to MP3 Converter) is for personal learning and research purposes only. The copyright of the music files converted using this software remains with the original copyright holders.

## Usage Restrictions

1. **Personal Use Only**: This software is for personal, non-commercial use only and may not be used for any commercial purpose.
2. **Copyright Respect**: Please ensure you have the right to convert the relevant music files and use the converted files only for personal legal purposes.
3. **Legal Compliance**: When using this software, please comply with the relevant copyright laws and regulations in your country or region.

## Limitation of Liability

1. **Copyright Liability**: The user is responsible for any copyright liability arising from the use of this software for conversion.
2. **Technical Risks**: The software may fail to convert due to version updates or other reasons, and the developer is not responsible.
3. **Data Security**: Users are responsible for the files to be converted, and the developer is not responsible for any data loss or security issues caused by using this software.

## Disclaimer

1. This software is provided "as is" without any form of warranty.
2. The developer does not guarantee that the software's functions will fully meet your needs.
3. Under no circumstances shall the developer be liable for any losses resulting from the use or inability to use this software.

## Legal Usage

Please use this software reasonably, respect the copyright of music works, and use this software only under legal and compliant circumstances. If your use infringes on the rights of others, you bear the consequences.
