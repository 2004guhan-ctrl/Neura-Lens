@echo off
echo NeuraLens - Predictive Vision System
echo ====================================
echo.
echo Installing dependencies...
pip install -r requirements.txt
echo.
echo Starting NeuraLens server...
echo.
echo Web Interface: http://localhost:5000
echo API Health: http://localhost:5000/api/health
echo.
echo Press Ctrl+C to stop the server
echo.
python app.py
pause
