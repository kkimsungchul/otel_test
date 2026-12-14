#### 파이썬 앱 : app.py

#### 리눅스 오텔 설정 파일 : customconfig_linux.yaml

#### 윈도우 오텔 설정 파일 : customconfig_window.yaml

#### 수집데이터 : logs.json , metrics.json , traces.json

#### AI한테 생성요청에 사용한 MD 파일 : OpenTelemetry_Zero_Code_Instrumentation_Plan.md

#### 윈도우 오텔 콜렉터 실행 파일 : otelcol-contrib_run_window.bat

#### 오텔 실행 프로그램 : otelcol.exe

#### 파이썬 설치 패키지 : requirements.txt

#### 파이썬 실행 : run_service.bat

#### 환경변수 설정 스크립트 : set_env.bat
※ 환경변수 설정 스크립트는 안쓰는거 같음

#### 데이터 흐름
윈도우 파이썬 앱 -> 리눅스 오픈텔레메트리 콜렉터 -> 윈도우 오픈텔레메트리 콜렉터
