#!/usr/bin/env python3
"""
OpenTelemetry를 사용하는 간단한 Flask 서비스
계측된 데이터를 OTLP 컬렉터로 전송
"""

import os
import sys
import logging

# 로깅 설정
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

try:
    from flask import Flask, jsonify
    from opentelemetry import trace, metrics
    from opentelemetry.sdk.trace import TracerProvider
    from opentelemetry.sdk.trace.export import BatchSpanProcessor
    from opentelemetry.sdk.metrics import MeterProvider
    from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader
    from opentelemetry.sdk.resources import SERVICE_NAME, Resource
    from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
    from opentelemetry.exporter.otlp.proto.grpc.metric_exporter import OTLPMetricExporter
    from opentelemetry.instrumentation.flask import FlaskInstrumentor
    from opentelemetry.instrumentation.requests import RequestsInstrumentor

    logger.info("OpenTelemetry 패키지 임포트 성공")
except ImportError as e:
    logger.error(f"OpenTelemetry 패키지 임포트 실패: {e}")
    sys.exit(1)

# OTEL 엔드포인트 설정 (기본값: 221.153.107.124:4317)
OTEL_ENDPOINT = os.getenv('OTEL_EXPORTER_OTLP_ENDPOINT', 'http://221.153.107.124:4317')
SERVICE_NAME_VAL = os.getenv('OTEL_SERVICE_NAME', 'python-otel-service')

logger.info(f"OpenTelemetry 설정 - Endpoint: {OTEL_ENDPOINT}, Service: {SERVICE_NAME_VAL}")

# 리소스 생성
resource = Resource(attributes={
    SERVICE_NAME: SERVICE_NAME_VAL,
    "environment": os.getenv('OTEL_ENVIRONMENT', 'development'),
    "version": os.getenv('OTEL_VERSION', '1.0.0'),
})

try:
    # Trace 설정 (Spans 수집)
    trace_exporter = OTLPSpanExporter(endpoint=OTEL_ENDPOINT)
    trace_provider = TracerProvider(resource=resource)
    trace_provider.add_span_processor(BatchSpanProcessor(trace_exporter))
    trace.set_tracer_provider(trace_provider)
    logger.info("Trace 설정 완료")

    # Metrics 설정 (메트릭 수집)
    metric_exporter = OTLPMetricExporter(endpoint=OTEL_ENDPOINT)
    metric_reader = PeriodicExportingMetricReader(metric_exporter)
    meter_provider = MeterProvider(resource=resource, metric_readers=[metric_reader])
    metrics.set_meter_provider(meter_provider)
    logger.info("Metrics 설정 완료")

    # Instrumentation 설정 (자동 계측)
    FlaskInstrumentor().instrument()
    RequestsInstrumentor().instrument()
    logger.info("Flask & Requests Instrumentation 설정 완료")
except Exception as e:
    logger.error(f"OpenTelemetry 설정 중 오류: {e}")
    logger.warning("OTLP Collector가 실행 중이지 않을 수 있습니다. 계속 실행합니다...")

# Flask 앱 생성
app = Flask(__name__)

# Flask instrumentation (앱 생성 후 호출)
FlaskInstrumentor().instrument_app(app)

# 메터 초기화 (커스텀 메트릭용)
meter = metrics.get_meter(__name__)
request_counter = meter.create_counter(
    "http_requests_total",
    description="총 HTTP 요청 수",
    unit="1"
)

@app.route('/health', methods=['GET'])
def health():
    """헬스 체크 엔드포인트"""
    request_counter.add(1, {"endpoint": "/health", "status": "success"})
    logger.info("헬스 체크 요청")
    return jsonify({
        "status": "healthy",
        "service": SERVICE_NAME_VAL,
        "message": "OpenTelemetry 계측이 활성화되어 있습니다."
    }), 200

@app.route('/api/data', methods=['GET'])
def get_data():
    """샘플 데이터 반환 엔드포인트"""
    tracer = trace.get_tracer(__name__)

    with tracer.start_as_current_span("process_data") as span:
        span.set_attribute("data.type", "sample")

        request_counter.add(1, {"endpoint": "/api/data", "status": "success"})

        data = {
            "id": 1,
            "name": "Sample Data",
            "value": 42,
            "timestamp": "2024-01-01T00:00:00Z"
        }

        logger.info(f"데이터 반환: {data}")
        return jsonify(data), 200

@app.route('/api/process', methods=['POST'])
def process():
    """데이터 처리 엔드포인트"""
    tracer = trace.get_tracer(__name__)

    with tracer.start_as_current_span("process_request") as span:
        span.set_attribute("operation", "process_data")

        try:
            request_counter.add(1, {"endpoint": "/api/process", "status": "success"})
            result = {
                "status": "processed",
                "message": "요청이 성공적으로 처리되었습니다."
            }
            logger.info("요청 처리 완료")
            return jsonify(result), 200
        except Exception as e:
            span.set_attribute("error", True)
            request_counter.add(1, {"endpoint": "/api/process", "status": "error"})
            logger.error(f"처리 중 오류: {str(e)}")
            return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/', methods=['GET'])
def index():
    """루트 엔드포인트"""
    request_counter.add(1, {"endpoint": "/", "status": "success"})
    return jsonify({
        "service": SERVICE_NAME_VAL,
        "version": "1.0.0",
        "endpoints": [
            "/health - 헬스 체크",
            "/api/data - 샘플 데이터 조회",
            "/api/process - 데이터 처리"
        ]
    }), 200

@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Not Found"}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Internal Server Error"}), 500

if __name__ == '__main__':
    logger.info(f"서비스 시작 - {SERVICE_NAME_VAL}")
    logger.info(f"OTLP 엔드포인트: {OTEL_ENDPOINT}")
    logger.info("http://localhost:5000에서 실행 중입니다.")
    logger.info("Ctrl+C로 종료할 수 있습니다.")
    logger.info("")

    # Flask 앱 실행
    app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)
