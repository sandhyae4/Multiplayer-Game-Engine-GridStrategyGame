@echo off
echo ========================================
echo   MULTIPLAYER GRID STRATEGY GAME
echo ========================================
echo.
echo Choose game mode:
echo 1. Start Server Only
echo 2. Human vs Human
echo 3. Human vs AI
echo 4. AI vs AI
echo 5. View Replay
echo 6. Run Tests
echo 7. Exit
echo.
set /p choice="Enter choice (1-7): "

if "%choice%"=="1" goto server
if "%choice%"=="2" goto human_vs_human
if "%choice%"=="3" goto human_vs_ai
if "%choice%"=="4" goto ai_vs_ai
if "%choice%"=="5" goto replay
if "%choice%"=="6" goto tests
if "%choice%"=="7" goto end

:server
echo.
echo Starting server...
start "Game Server" cmd /k "python server.py"
goto end

:human_vs_human
echo.
echo Starting server and 2 human players...
start "Game Server" cmd /k "python server.py"
timeout /t 2 /nobreak >nul
start "Player 1" cmd /k "python play_game.py"
timeout /t 1 /nobreak >nul
start "Player 2" cmd /k "python play_game.py"
goto end

:human_vs_ai
echo.
echo Starting server, human player, and AI...
start "Game Server" cmd /k "python server.py"
timeout /t 2 /nobreak >nul
start "Human Player" cmd /k "python play_game.py"
timeout /t 1 /nobreak >nul
start "AI Player" cmd /k "python ai_player.py"
goto end

:ai_vs_ai
echo.
echo Starting server and 2 AI players...
start "Game Server" cmd /k "python server.py"
timeout /t 2 /nobreak >nul
start "AI Player 1" cmd /k "python ai_player.py"
timeout /t 1 /nobreak >nul
start "AI Player 2" cmd /k "python ai_player.py"
goto end

:replay
echo.
python replay_viewer.py
pause
goto end

:tests
echo.
python test_game.py
pause
goto end

:end
echo.
echo Done!
