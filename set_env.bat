@echo off
REM OpenTelemetry 환경 변수 설정 스크립트

echo.
echo ========================================
echo OpenTelemetry 환경 변수 설정
echo ========================================
echo.

REM OTLP Collector 엔드포인트 설정
set OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4317
echo [설정] OTEL_EXPORTER_OTLP_ENDPOINT=%OTEL_EXPORTER_OTLP_ENDPOINT%

REM 서비스 이름 설정
set OTEL_SERVICE_NAME=python-otel-service
echo [설정] OTEL_SERVICE_NAME=%OTEL_SERVICE_NAME%

REM 환경 설정
set OTEL_ENVIRONMENT=development
echo [설정] OTEL_ENVIRONMENT=%OTEL_ENVIRONMENT%

REM 버전 설정
set OTEL_VERSION=1.0.0
echo [설정] OTEL_VERSION=%OTEL_VERSION%

REM 샘플링 설정 (모두 추적: always_on)
set OTEL_TRACES_SAMPLER=always_on
echo [설정] OTEL_TRACES_SAMPLER=%OTEL_TRACES_SAMPLER%

REM 로그 레벨 설정
set OTEL_LOG_LEVEL=INFO
echo [설정] OTEL_LOG_LEVEL=%OTEL_LOG_LEVEL%

REM Python 버퍼링 비활성화 (실시간 로그 출력)
set PYTHONUNBUFFERED=1
echo [설정] PYTHONUNBUFFERED=1

echo.
echo ========================================
echo 환경 변수 설정 완료
echo ========================================
echo.
