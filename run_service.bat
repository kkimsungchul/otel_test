@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion

echo.
echo ========================================
echo OpenTelemetry Flask Service
echo ========================================
echo.

set SCRIPT_DIR=%~dp0
cd /d %SCRIPT_DIR%

set VENV_PATH=%SCRIPT_DIR%venv

if not exist "%VENV_PATH%" (
    echo Creating virtual environment...
    python -m venv %VENV_PATH%
    if errorlevel 1 (
        echo Failed to create virtual environment
        pause
        exit /b 1
    )
)

call "%VENV_PATH%\Scripts\activate.bat"
if errorlevel 1 (
    echo Failed to activate virtual environment
    pause
    exit /b 1
)

echo.
echo Installing packages...
pip install -q Flask opentelemetry-api opentelemetry-sdk opentelemetry-exporter-otlp

echo.
echo ========================================
echo Service Starting
echo ========================================
echo.
echo OTEL Endpoint: http://221.153.107.124:4317
echo Service Name: python-otel-service
echo Web Access: http://localhost:5000
echo.
echo API Endpoints:
echo   GET  / - Service info
echo   GET  /health - Health check
echo   GET  /api/data - Sample data
echo   POST /api/process - Process data
echo.
echo Press Ctrl+C to stop the service
echo.

set OTEL_EXPORTER_OTLP_ENDPOINT=http://221.153.107.124:4317
set OTEL_SERVICE_NAME=python-otel-service
set OTEL_ENVIRONMENT=development
set PYTHONUNBUFFERED=1

python app.py

pause
