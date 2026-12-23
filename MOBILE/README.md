# SWITCH-ZERO Mobile Companion (초기 설계)

## 목적
Android 휴대폰을 조이콘 입력 확인 및 PC 상태 전달용 보조 화면으로 사용합니다. 이 앱은 Switch의 부팅·인증·보안 영역을 조작하지 않습니다.

## 첫 버전 범위
- Android가 인식한 외부 입력 장치 목록 표시
- 조이콘 버튼 입력 이벤트를 화면에 표시
- 사용자가 직접 입력한 PC 주소로 상태 JSON 전송
- 가상 상태만 표시: `DISCONNECTED`, `CONTROLLER_SEEN`, `PC_LINKED`, `SIMULATION_ONLY`
- 연결 대상 자동 검색, 콘솔 명령 전송, 페이로드 주입, 인증 우회 기능은 포함하지 않음

## 연결 구조
```text
Joy-Con --Bluetooth/HID--> Android phone
                              |
                              | user-configured local network endpoint
                              v
                         PC companion
                              |
                              v
                    host-only simulation tools

Nintendo Switch is not controlled or modified by this app.
```

## 조이콘 호환성
Android 버전, 제조사 Bluetooth/HID 처리, Joy-Con 모델에 따라 인식 여부와 버튼 매핑이 달라질 수 있습니다. Android의 입력 장치 API로 확인하며, 조이콘이 반드시 연결된다고 가정하지 않습니다.

## PC 통신 규칙
- 사용자가 직접 PC 주소와 포트를 입력합니다.
- 상태 JSON만 전송합니다. 명령 실행, 파일 전송, 펌웨어 쓰기 기능은 없습니다.
- 첫 구현은 로컬 네트워크의 테스트용 PC 수신기만 대상으로 합니다.
- 통신 실패는 화면에 오류로 표시하며 자동 재시도 폭주를 하지 않습니다.

## 상태
설계 및 구현 기준 문서입니다. APK 빌드, 실제 휴대폰 조이콘 호환성, PC 수신기 연결은 아직 검증되지 않았습니다.

## Android 앱 소스 초안
초기 Android 프로젝트 소스는 `android-app/`에 있습니다.
- Android Studio에서 `MOBILE/android-app` 폴더를 프로젝트로 엽니다.
- Gradle 동기화 후 Android 기기에 실행합니다.
- 현재는 앱 소스 초안이며 APK 빌드 및 실기기 검증은 아직 하지 않았습니다.
- 조이콘이 Android에서 표준 입력 장치로 노출되는 경우 목록에 표시됩니다. 기기별 호환성은 보장되지 않습니다.
- 키 입력은 앱 화면이 포커스를 가진 상태에서만 감지될 수 있습니다.
- pc_receiver.py는 상태 전용 HTTP 수신기입니다. Switch 명령이나 파일 쓰기는 지원하지 않습니다.
- 수신기는 신뢰할 수 있는 개인 Wi-Fi에서만 실행하세요. 인증 기능이 없는 초기 개발용 서버이므로 공용 Wi-Fi나 인터넷에 노출하지 마세요.
- 선택적으로 Secure Installer Flow 결과 JSON을 --route-result로 지정하면 휴대폰에 두 경로의 dry-run 상태를 반환합니다.
- 실제 APK 빌드와 기기 간 통신 테스트는 아직 수행하지 않았습니다.
- 예시 주소는 사용자가 직접 지정해야 하며 자동 네트워크 검색은 하지 않습니다.


## PC 수신기 로컬 테스트
저장소 루트에서 다음 명령으로 loopback 전용 단위 테스트를 실행할 수 있습니다.

```sh
python -m unittest MOBILE.test_pc_receiver -v
```

이 테스트는 127.0.0.1 내부에서만 HTTP 요청을 보내며 실제 휴대폰이나 Switch에는 연결하지 않습니다.


## GitHub Actions APK 빌드
- `.github/workflows/host-tests.yml`의 `android-debug-apk` 작업이 Ubuntu 호스트에서 Java 17, Gradle 8.9, Android SDK platform 35/build-tools 35.0.0으로 디버그 APK를 빌드합니다.
- Android SDK 패키지는 호스트 이미지의 `ANDROID_HOME` 아래 `sdkmanager`로 설치합니다. 라이선스 입력 파이프는 `pipefail`을 잠시 해제해 `yes` 프로세스의 정상적인 조기 종료가 작업 실패로 처리되지 않도록 했습니다.
- 빌드 성공 시 Actions 실행 페이지의 Artifacts에서 `SWITCH-ZERO-Mobile-debug`를 받을 수 있습니다.
- 2026-12-23 GitHub Actions Run #15에서 `assembleDebug`와 artifact 업로드가 성공했습니다. 산출물 이름은 `SWITCH-ZERO-Mobile-debug`입니다.
- 빌드 성공은 APK 생성 확인을 의미하지만, 휴대폰 설치·실행·조이콘 입력·PC 연결은 아직 검증되지 않았습니다.
- 생성되는 APK는 테스트용 debug APK이며 정식 배포용 서명 APK가 아닙니다.
