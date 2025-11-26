@echo off
echo NeuraLens - Localhost Server
echo ============================
echo.

echo Checking for Python...
python --version >nul 2>&1
if %errorlevel% == 0 (
    echo ✅ Python found!
    echo.
    echo Installing dependencies...
    pip install flask flask-cors opencv-python numpy pillow
    echo.
    echo Starting NeuraLens server...
    echo.
    echo 🌐 Web Interface: http://localhost:5000
    echo 🔧 API Health: http://localhost:5000/api/health
    echo.
    echo Press Ctrl+C to stop the server
    echo.
    python app.py
    goto :end
)

echo ❌ Python not found. Trying alternative methods...
echo.

echo Checking for Node.js...
node --version >nul 2>&1
if %errorlevel% == 0 (
    echo ✅ Node.js found!
    echo.
    echo Setting up Node.js server...
    python run_with_nodejs.py
    echo.
    echo Starting Node.js server...
    echo.
    echo 🌐 Web Interface: http://localhost:5000
    echo.
    node server.js
    goto :end
)

echo ❌ Neither Python nor Node.js found.
echo.
echo Please install one of the following:
echo.
echo Option 1: Install Python
echo - Download from: https://www.python.org/downloads/
echo - Make sure to check "Add Python to PATH"
echo.
echo Option 2: Install Node.js
echo - Download from: https://nodejs.org/
echo.
echo Option 3: Use Microsoft Store
echo - Search for "Python 3.11" or "Node.js"
echo.
echo After installation, run this script again.
echo.
pause

:end

