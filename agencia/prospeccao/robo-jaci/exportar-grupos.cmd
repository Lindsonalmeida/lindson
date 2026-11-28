@echo off
rem Exporta os numeros dos grupos para a pasta exportados (CSV). Feche o Robo Jaci antes.
cd /d "%~dp0"
node "%~dp0exportar-grupos.js"
pause
