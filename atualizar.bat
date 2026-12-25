@echo off
echo Atualizando TV Jogos...
powershell -Command "Invoke-WebRequest 'https://codeload.github.com/brunolealx/tv-jogos/zip/refs/heads/main' -OutFile \"$env:TEMP\tv-jogos.zip\"; Expand-Archive \"$env:TEMP\tv-jogos.zip\" -DestinationPath \"$env:TEMP\tv-jogos-novo\" -Force; Copy-Item \"$env:TEMP\tv-jogos-novo\tv-jogos-main\*\" -Destination '%~dp0' -Recurse -Force -Exclude roms,atualizar.bat"
echo Pronto! Suas ROMs foram mantidas.
pause
