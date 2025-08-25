@echo off

:: 设置命令提示符编码为UTF-8
chcp 65001 >nul

:: 启动PowerShell并运行脚本
powershell -ExecutionPolicy Bypass -File "f:\bjhsp\start_services.ps1"

:: 暂停以查看输出
pause