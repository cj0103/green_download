# GreenDownloader - 绿色下载工具

<div align="center">

![GreenDownloader](https://img.shields.io/badge/Windows-10/11-blue?logo=windows)
![Python](https://img.shields.io/badge/Python-3.6+-green?logo=python)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Version](https://img.shields.io/badge/Version-1.0.0-orange)

一个轻量级的Windows绿色下载工具，支持断点续传、多任务管理。

[English](README.md) | 简体中文

</div>

---

## ✨ 功能特点

- ✅ **断点续传** - 支持暂停/继续下载，意外中断不丢失进度
- ✅ **多任务并行** - 同时下载多个文件（默认3个并发）
- ✅ **绿色软件** - 无需安装，exe文件直接运行
- ✅ **任务管理** - 开始、暂停、删除、重试任务
- ✅ **自动保存** - 关闭程序自动保存任务状态
- ✅ **简洁界面** - 图形化操作，易于使用

---

## 📦 下载安装

### 方式一：直接下载exe（推荐）

前往 [Releases](https://github.com/yourusername/GreenDownloader/releases) 页面下载最新版本的 `GreenDownloader.exe`

### 方式二：从源码运行

```bash
# 克隆项目
git clone https://github.com/yourusername/GreenDownloader.git
cd GreenDownloader

# 运行程序
python green_downloader.py
```

### 方式三：自行打包exe

```bash
# 安装依赖
pip install -r requirements.txt

# 打包exe
pyinstaller --onefile --noconsole --name "GreenDownloader" green_downloader.py

# 生成的exe在 dist/GreenDownloader.exe
```

---

## 🚀 使用说明

### 基本操作

1. **新建下载任务**
   - 点击「新建任务」按钮
   - 输入下载URL（支持HTTP/HTTPS）
   - 选择保存位置
   - 点击「确定」开始下载

2. **管理任务**
   - 选中任务后点击「暂停」可暂停下载
   - 点击「开始」可继续下载
   - 点击「删除」可移除任务

3. **断点续传**
   - 程序关闭后重新打开会自动恢复任务
   - 支持暂停后继续下载

### 界面说明

```
┌─────────────────────────────────────────────────────┐
│  GreenDownloader - 绿色下载工具               ─ □ x│
├─────────────────────────────────────────────────────┤
│  [新建任务] [开始] [暂停] [删除] [清空完成]          │
├─────────────────────────────────────────────────────┤
│  文件名      │ 大小    │ 进度   │ 速度    │ 状态   │
│  ─────────────────────────────────────────────────  │
│  test.zip    │ 100 MB  │ 45%    │ 2.5 MB/s│下载中  │
│  document.pdf│ 5.2 MB  │ 100%   │ --      │已完成  │
├─────────────────────────────────────────────────────┤
│  正在下载 (2/3)                                     │
└─────────────────────────────────────────────────────┘
```

---

## 📝 项目结构

```
GreenDownloader/
├── green_downloader.py    # 主程序
├── requirements.txt       # Python依赖
├── README.md              # 项目说明（英文）
├── README_CN.md           # 项目说明（中文）
├── LICENSE                # MIT许可证
└── .gitignore             # Git忽略配置
```

---

## 🔧 技术栈

- **编程语言**: Python 3.6+
- **图形界面**: tkinter（Python内置）
- **网络请求**: urllib（Python内置）
- **打包工具**: PyInstaller

---

## 🤝 贡献指南

欢迎贡献代码！请遵循以下步骤：

1. Fork 本项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 提交 Pull Request

---

## 📄 许可证

本项目采用 MIT License - 详见 [LICENSE](LICENSE) 文件

---

## 🙏 致谢

- 感谢所有贡献者的支持
- 基于 Python tkinter 图形库

---

## 📧 联系方式

- 项目主页: https://github.com/cj0103/green_download
- 问题反馈: https://github.com/cj0103/green_download/issues

---

<div align="center">

**如果本项目对您有帮助，欢迎 ⭐ Star 支持！**

</div>
