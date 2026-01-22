# Green Downloader 绿色下载工具

## 功能特点
- ✅ 断点续传 - 意外中断后重新打开继续下载
- ✅ 多任务并行 - 支持同时下载多个文件
- ✅ 图形界面 - 简洁易用的界面设计
- ✅ 任务管理 - 开始、暂停、删除任务
- ✅ 自动保存 - 关闭后自动保存任务状态

## 使用方法

### 方法1：直接运行Python版本
```bash
# 安装依赖（Python 3.6+）
pip install -r requirements.txt

# 运行程序
python green_downloader.py
```

### 方法2：使用exe版本（推荐）
1. 下载 `GreenDownloader.exe`
2. 双击直接运行，无需安装

## 打包exe
```bash
# 安装pyinstaller
pip install pyinstaller

# 打包命令
pyinstaller --onefile --noconsole --name "GreenDownloader" green_downloader.py
```

## 下载测试
您可以测试以下URL：
- https://speed.hetzner.de/1GB.bin (1GB测试文件)
- https://proof.ovh.net/files/1Mb.dat (1MB测试文件)

## 文件说明
- `green_downloader.py` - 主程序
- `download_tasks.json` - 任务记录文件（自动生成）
- `GreenDownloader.exe` - 打包后的exe文件
