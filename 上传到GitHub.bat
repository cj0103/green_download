@echo off
echo ========================================
echo   GreenDownloader Git上传脚本
echo ========================================
echo.

REM 检查是否在Git仓库中
if not exist .git (
    echo [1] 初始化新的Git仓库
    git init
    echo.
)

REM 添加远程仓库（请将URL替换为您的仓库地址）
echo [2] 添加远程仓库...
git remote add origin https://github.com/cj0103/green_download.git
echo.

REM 添加所有文件
echo [3] 添加文件到暂存区...
git add .
echo.

REM 查看状态
echo [4] 当前状态：
git status
echo.

REM 提交
echo [5] 输入提交信息：
set /p commit_msg="请输入提交信息（直接回车使用默认值）: "
if "%commit_msg%"=="" set commit_msg=Initial release: GreenDownloader v1.0.0
git commit -m "%commit_msg%"
echo.

REM 推送
echo [6] 推送到GitHub...
git push -u origin master
echo.

echo ========================================
echo   上传完成！
echo ========================================
echo.
echo 下次更新时，只需运行：
echo   git add .
echo   git commit -m "更新说明"
echo   git push
echo.
pause
