# Virtual Secure Boot (호스트 전용)

## 목적
Mariko의 실제 인증을 우회하거나 기기에 인증 성공을 위조해 전달하는 도구가 아닙니다. 공개 문서로 알려진 부팅 단계의 개념을 PC 안에서 추상화해, 정상·실패·정보 부족 상태가 Android 설치 흐름에 어떻게 영향을 주는지 시험합니다.

## 모델 경계
- 입력은 사람이 만든 JSON 시나리오뿐이며, Switch·USB·eMMC·BootROM과 통신하지 않습니다.
- 실제 Nintendo 서명, 비밀키, 퓨즈 값 또는 인증 토큰을 생성·위조·검증하지 않습니다.
- `trusted`는 시뮬레이터 안에서만 쓰는 가상 상태입니다. 실제 기기의 신뢰를 의미하지 않습니다.
- 실제 부팅 경로가 확인되지 않으면 Android 설치 단계는 차단 상태로 유지합니다.

## 부팅 단계
1. `bootrom_model`: 가상 BCT 신뢰 입력의 상태 확인
2. `package1_model`: 가상 Package1 입력의 상태 확인
3. `handoff_model`: 다음 단계로의 가상 제어 전달
4. `android_installer_model`: 모든 가상 단계가 성공일 때만 시뮬레이션상 설치 준비 완료

## 실행
Python 3 환경에서:
```sh
python simulator.py examples/success.json
python simulator.py examples/rejected.json
python installer_flow.py examples/success.json examples/android_package.json
python -m unittest -v
```

성공 시나리오도 실제 콘솔 인증을 통과했다는 뜻이 아닙니다. 모델의 상태 전이만 검증합니다.

## Android 설치 흐름 연결
`installer_flow.py`는 가상 부팅 결과와 Android 패키지 메타데이터를 함께 확인해 설치 계획만 출력합니다.
- 성공 결과는 `dry_run_ready`이며 실제 설치·복사·파티션 변경은 하지 않습니다.
- 거부/미확인 인증 단계 또는 누락된 패키지 정보가 있으면 `blocked`를 반환합니다.
- USB, eMMC, 콘솔 또는 실제 부트 체인과 통신하지 않습니다.

## 테스트 상태
현재 저장소에서 가져온 시뮬레이터 및 통합 흐름 소스를 기준으로 호스트 테스트 8개가 통과했습니다. GitHub Actions나 실제 콘솔 테스트를 수행했다는 뜻은 아닙니다.
