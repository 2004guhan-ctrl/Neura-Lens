@echo off
echo NeuraLens - Python Installation Helper
echo =====================================
echo.
echo This script will help you install Python and run NeuraLens
echo.
echo Option 1: Install Python from Microsoft Store
echo - Open Microsoft Store
echo - Search for "Python 3.11" or "Python 3.12"
echo - Click Install
echo.
echo Option 2: Download from python.org
echo - Go to https://www.python.org/downloads/
echo - Download Python 3.11 or 3.12
echo - IMPORTANT: Check "Add Python to PATH" during installation
echo.
echo Option 3: Use Windows Package Manager (if available)
winget install Python.Python.3.11
echo.
echo After installing Python, run: python --version
echo Then run: python app.py
echo.
pause

