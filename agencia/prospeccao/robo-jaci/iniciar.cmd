@echo off
rem Robô Jaci: deixa ligado e religa sozinho se cair.
cd /d "%~dp0"
title Robo Jaci
:loop
node "%~dp0robo.js"
echo Robo Jaci parou. Reiniciando em 1 minuto...
timeout /t 60 >nul
goto loop
