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


## Android 파일 무결성 검사
`package_inspector.py`는 Android 패키지 매니페스트에 지정된 로컬 파일을 읽고 SHA-256 및 기본 메타데이터를 확인합니다.
```sh
python package_inspector.py examples/package_manifest.json
```
- 지원 확장자: `.zip`, `.img`, `.bin`, `.tar` (테스트 fixture용 `.txt` 포함)
- 매니페스트 폴더 바깥 경로, 상위 폴더 이동, 누락된 파일, 지원하지 않는 확장자, 해시 불일치는 차단합니다.
- 파일을 압축 해제하거나 실행·설치하지 않습니다.
- SHA-256 일치는 파일이 기준 매니페스트와 동일하다는 무결성 검사일 뿐, Nintendo 또는 Switchroot의 서명·출처를 인증하지 않습니다.
- 예시 payload는 동작하지 않는 테스트용 텍스트입니다.

새 검사기용 unittest 6개를 추가했습니다. 동일한 검사 로직을 로컬 임시 디렉터리에서 검증한 6개 테스트는 통과했으며, 저장소에 있는 테스트 파일 자체의 실행은 아직 확인하지 않았습니다.


## 시스템 앱 표시명 위장 탐지 실험
`identity_security_test.py`는 합성 앱 식별정보를 가상 정책과 비교합니다.
```sh
python identity_security_test.py examples/fake_system_app.json
python identity_security_test.py examples/synthetic_trusted_app.json
python -m unittest test_identity_security_test.py -v
```
- 표시 이름(예: "System Settings")만으로 신뢰하지 않습니다.
- 합성 package ID, signer ID, origin 값이 정책과 일치하지 않으면 차단합니다.
- 시스템 앱 이름을 흉내 낸 불일치는 `system_label_spoof_attempt`로 분류합니다.
- 이 정책값은 테스트용 문자열이며 실제 OS 서명·시스템 파티션 검증이 아닙니다.
- 실제 시스템 앱 위장, 서명 위조, 보안 검사 우회 또는 콘솔 통신은 수행하지 않습니다.

새 identity 검사 테스트 5개는 동일한 로직을 로컬에서 실행해 통과했습니다. GitHub Actions 및 실기기 검증은 하지 않았습니다.


## 통합 보안 검사 흐름 (호스트 전용)
`secure_installer_flow.py`는 기존 가상 부팅 모델, 합성 앱 신원 정책, Android artifact SHA-256 검사를 한 번에 실행해 dry-run 결과를 만듭니다.

```sh
python secure_installer_flow.py examples/success.json examples/android_package.json examples/synthetic_trusted_app.json examples/package_manifest.json
python -m unittest test_secure_installer_flow.py -v
```

- 세 검사 중 하나라도 실패하거나 정보가 부족하면 `blocked`입니다.
- 모든 검사가 통과해도 결과는 `dry_run_ready`일 뿐 실제 설치 가능 또는 콘솔 인증 성공을 의미하지 않습니다.
- 합성 신원 정책은 실제 OS 서명 검증이 아니며, artifact 해시는 매니페스트와의 무결성 비교입니다.
- 실제 Switch, USB, eMMC, SD 카드 또는 파티션에 접근하거나 쓰지 않습니다.
- 새 통합 테스트 4개를 추가했습니다. 이 테스트 파일은 아직 실행 결과를 확인하지 않았습니다.


## 동시 다중 경로 부하·복구 모델 (호스트 전용)
`parallel_load_model.py`는 여러 가상 경로의 작은 합성 부하값을 동시에 평가하고, 모델 임계값 초과 및 복구 후 보안 재검사 상태를 기록합니다.

```sh
python parallel_load_model.py examples/parallel_load.json
python -m unittest test_parallel_load_model.py -v
```

입력 예시:
```json
{
  "paths": [
    {"name": "A", "synthetic_load": 40},
    {"name": "B", "synthetic_load": 40},
    {"name": "C", "synthetic_load": 40}
  ],
  "overload_threshold": 100,
  "post_recovery_security": "unknown"
}
```

- 경로는 최대 8개, 각 합성 부하값은 0~100으로 제한됩니다.
- 실제 CPU·메모리 과부하를 만들지 않습니다. 경로별 정수값만 동시에 계산합니다.
- 과부하로 모델링된 경우 복구 단계를 기록한 뒤 보안 상태를 다시 확인합니다.
- 재검사 결과가 `rejected` 또는 `unknown`이면 `blocked`로 처리합니다.
- `trusted`여도 결과는 `recovered_and_revalidated`일 뿐이며 Android 설치는 계속 차단됩니다.
- 실제 Switch, USB, eMMC, SD 카드, BootROM 또는 HOS와 통신하지 않습니다.
- 새 테스트 7개를 추가했습니다. 저장소 테스트 파일 실행 결과는 아직 확인하지 않았습니다.


## 통합 설치 흐름 연결
선택적 다중 경로 부하 시나리오를 통합 dry-run 흐름에 전달할 수 있습니다.

```sh
python secure_installer_flow.py examples/success.json examples/android_package.json examples/synthetic_trusted_app.json examples/package_manifest.json examples/parallel_load.json
python -m unittest test_secure_installer_flow.py -v
```

- 다중 경로 모델 결과는 진단 정보로만 포함됩니다.
- 이 진단을 포함한 실행은 Android 설치를 승인하지 않고 `blocked`로 끝납니다.
- 복구 후 가상 상태가 `trusted`여도 실제 기기의 인증이나 설치 가능성을 뜻하지 않습니다.
- 통합 테스트 2개를 추가했으며, 저장소 테스트 실행 결과는 아직 확인하지 않았습니다.


## 대체 패키지 경로 비교 모델 (호스트 전용)
`package_route_model.py`는 일반 파일 전달과 별도 설치 관리자 경로를 합성 입력으로 비교합니다.

```sh
python package_route_model.py examples/alternate_route.json
python -m unittest test_package_route_model.py -v
```

- 허용된 가상 경로는 `direct_file`, `managed_installer`입니다.
- 패키지 형식과 artifact 무결성 상태, 가상 부팅 게이트 상태를 각각 검사합니다.
- 설치 관리자나 파일 형식을 바꾸어도 BootROM·서명 검증·하드웨어 보안을 건너뛸 수 없으며, 부팅 게이트가 `unknown` 또는 `rejected`이면 차단합니다.
- `dry_run_ready`는 호스트 전용 모델 결과일 뿐 실제 Switch 설치 가능성을 뜻하지 않습니다.
- 실제 파일 실행·압축 해제·설치·USB·eMMC·콘솔 접근은 수행하지 않습니다.
- 새 테스트 8개를 추가했습니다. 저장소 테스트 실행 및 GitHub Actions 결과는 아직 확인하지 않았습니다.


## Secure Installer Flow의 대체 경로 비교 연결
통합 흐름에 선택적 `alternate_route.json`을 추가하면 동일한 가상 부팅 게이트와 artifact 검사 결과를 사용해 `direct_file`과 `managed_installer` 두 경로를 나란히 비교합니다.

```sh
python secure_installer_flow.py examples/success.json examples/android_package.json examples/synthetic_trusted_app.json examples/package_manifest.json examples/parallel_load.json examples/alternate_route.json
```

- `alternate_route.json`은 `package_format`만 지정합니다. 부팅 신뢰 상태와 artifact 무결성 상태는 기존 통합 검사 결과에서 파생합니다.
- 두 경로 모두 같은 부팅 및 파일 무결성 게이트를 통과해야 비교 결과가 `comparison_complete`가 됩니다.
- 비교 결과는 호스트 전용 `dry_run_ready` 판정에만 포함되며 실제 설치, 보안 우회, USB 또는 콘솔 접근을 수행하지 않습니다.
- 새 통합 테스트 3개를 추가했습니다. 저장소 테스트 실행 및 GitHub Actions 결과는 별도로 확인해야 합니다.
