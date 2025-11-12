@echo off
chcp 65001 >nul
echo NCM转MP3转换器
echo ================================
echo.

REM 检查Python是否已安装
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python。请确保已安装Python并将其添加到系统PATH中。
    pause
    exit /b 1
)

REM 检查依赖是否已安装
echo 正在检查依赖...
python -c "import ncmdump" >nul 2>&1
if errorlevel 1 (
    echo 未找到ncmdump库，正在安装...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo 依赖安装失败，请手动运行: pip install -r requirements.txt
        pause
        exit /b 1
    )
)

echo 启动NCM转MP3转换器...
echo.
python ncm_to_mp3_converter.py

pause