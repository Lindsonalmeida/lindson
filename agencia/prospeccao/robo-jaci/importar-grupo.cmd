@echo off
rem Importar grupo Jaci: le os participantes do grupo da clinica e coloca na fila do robo (mensagem no PRIVADO, nunca no grupo).
rem Feche o Robo Jaci antes. Opcional: cole o link de convite do grupo quando pedir.
cd /d "%~dp0"
set /p L=Cole o link de convite do grupo (ou ENTER para escolher na lista): 
node "%~dp0importar-grupo.js" %L%
pause
