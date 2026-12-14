# Python OpenTelemetry Zero-Code Instrumentation 계획

## 개요
Zero-code instrumentation은 애플리케이션 코드 수정 없이 환경 변수와 에이전트를 통해 자동으로 텔레메트리 데이터를 수집하는 방식입니다.
OpenTelemetry Python 자동 계측을 사용하여 traces, metrics, logs를 자동으로 생성합니다.

---

## 1. 사전 준비

### 1.1 필요한 패키지 설치
```bash
# 기본 OpenTelemetry 패키지
pip install opentelemetry-api
pip install opentelemetry-sdk

# Python 자동 계측 에이전트
pip install opentelemetry-instrumentation

# 주요 계측 도구 (필요에 따라 선택)
pip install opentelemetry-instrumentation-requests       # HTTP 요청
pip install opentelemetry-instrumentation-flask         # Flask
pip install opentelemetry-instrumentation-django        # Django
pip install opentelemetry-instrumentation-fastapi       # FastAPI
pip install opentelemetry-instrumentation-sqlalchemy    # SQLAlchemy
pip install opentelemetry-instrumentation-pymongo       # MongoDB
pip install opentelemetry-instrumentation-redis         # Redis

# Exporter (데이터 전송)
pip install opentelemetry-exporter-otlp              # OTLP 프로토콜
pip install opentelemetry-exporter-jaeger            # Jaeger (optional)
pip install opentelemetry-exporter-zipkin            # Zipkin (optional)
```

### 1.2 프로젝트 구조 확인
- Python 애플리케이션 (Flask, Django, FastAPI 등)
- 엔드포인트 정보 (사용자가 제공할 예정)

---

## 2. Zero-Code Instrumentation 설정

### 2.1 에이전트 설정 방식 (권장)
```bash
# 환경 변수로 에이전트 자동 활성화
export OTEL_INSTRUMENTOR_PROVIDER=default
export OTEL_SDK_DISABLED=false

# 추적 대상 설정
export OTEL_PYTHON_INSTRUMENTED_LIBRARIES=requests,flask,sqlalchemy

# 수집 설정
export OTEL_TRACES_EXPORTER=otlp
export OTEL_METRICS_EXPORTER=otlp
export OTEL_LOGS_EXPORTER=otlp
```

### 2.2 환경 변수 주요 설정

| 변수 | 설명 | 예시 |
|------|------|------|
| `OTEL_EXPORTER_OTLP_ENDPOINT` | OTLP 수신 엔드포인트 | `http://localhost:4317` |
| `OTEL_SERVICE_NAME` | 서비스명 | `my-python-app` |
| `OTEL_INSTRUMENTATION_ENABLED` | 계측 활성화 여부 | `true` |
| `OTEL_TRACES_SAMPLER` | 샘플링 정책 | `always_on`, `always_off`, `traceidratio` |
| `OTEL_TRACES_SAMPLER_ARG` | 샘플링 비율 | `0.1` (10%) |
| `OTEL_RESOURCE_ATTRIBUTES` | 리소스 속성 | `environment=production,version=1.0` |

---

## 3. 애플리케이션 시작 방식

### 3.1 Option A: Python 에이전트 사용 (가장 간단)
```bash
# 설치
pip install opentelemetry-auto-instrumentation

# 실행
opentelemetry-instrument python app.py
```

### 3.2 Option B: 환경 변수 + 간단한 초기화 코드
최소한의 코드 수정 (app.py 시작부에만):
```python
import sys
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.instrumentation.auto_instrumentation_package import install_all_instrumentation

# 자동 계측 설치
install_all_instrumentation()

# OTLP Exporter 설정 (엔드포인트는 환경변수에서 읽음)
otlp_exporter = OTLPSpanExporter()
trace_provider = TracerProvider()
trace_provider.add_span_processor(BatchSpanProcessor(otlp_exporter))

# 이후 애플리케이션 로직은 그대로 진행
# Flask/Django/FastAPI 앱 시작...
```


## 참고 자료
- [OpenTelemetry Python 공식 문서](https://opentelemetry.io/docs/instrumentation/python/)
- [OTLP Exporter 설정](https://opentelemetry.io/docs/reference/specification/protocol/exporter/)
- [자동 계측 패키지](https://opentelemetry.io/docs/instrumentation/python/automatic/)
