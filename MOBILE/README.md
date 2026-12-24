# SWITCH-ZERO Mobile Companion (오프라인 로컬 기록)

## 목적
Android 휴대폰에서 입력 장치 목록과 마지막 버튼 입력을 확인하고, 현재 상태를 휴대폰 내부 저장소에 기록합니다. PC나 네트워크 연결은 필요하지 않습니다.

## 기능
- Android가 인식한 입력 장치 목록 표시
- 앱 화면이 포커스를 가진 상태에서 버튼 입력 이벤트 표시
- 현재 상태를 휴대폰 내부 SharedPreferences에 저장
- 저장된 마지막 기록의 시각과 입력 내용을 화면에서 확인
- 시뮬레이션 전용 상태 유지: `simulation_only`, `console_access=false`

## 제한
- Nintendo Switch에 연결하거나 제어하지 않습니다.
- Switch 부팅·인증·보안 영역을 조작하지 않습니다.
- 명령 전송, 펌웨어 쓰기, 인증 우회, PC 통신 기능은 없습니다.
- 저장 데이터는 앱의 내부 저장소에 있으며 앱 데이터 삭제 또는 앱 제거 시 함께 삭제될 수 있습니다.

## 빌드
GitHub Actions의 `android-debug-apk` 작업이 Android debug APK를 빌드하고 `SWITCH-ZERO-Mobile-debug` artifact로 업로드합니다. 빌드 성공은 실기기 입력 장치 호환성 검증을 의미하지 않습니다.
