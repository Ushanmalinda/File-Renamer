@echo off
REM Easy File Renamer - Windows Launcher
REM Double-click this file to run the application

echo Starting Easy File Renamer...
python file_renamer.py

if errorlevel 1 (
    echo.
    echo Error: Failed to start the application.
    echo Make sure Python is installed and in your PATH.
    echo.
    pause
)
