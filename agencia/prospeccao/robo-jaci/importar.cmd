@echo off
rem Arraste o arquivo de contatos (.csv ou .vcf) em cima deste ícone, ou rode: importar.cmd contatos.vcf
cd /d "%~dp0"
if "%~1"=="" (echo Arraste o arquivo de contatos em cima deste icone. & pause & exit /b 1)
set /p R=Todos esses contatos sao de Ze Doca, Araguana ou Gov. Newton Bello? (s/n) 
if /i "%R%"=="s" (node "%~dp0importar.js" "%~1" --regiao) else (node "%~dp0importar.js" "%~1")
pause
