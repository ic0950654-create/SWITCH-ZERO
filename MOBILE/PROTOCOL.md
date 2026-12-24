# Mobile Companion 로컬 기록 형식

앱은 현재 상태를 PC로 보내지 않고 Android 앱 내부 저장소에 기록합니다.

기록 예시:

```json
{
  "app": "SWITCH-ZERO-Mobile",
  "mode": "simulation_only",
  "controller_connected": false,
  "controller_name": "인식된 입력 장치 목록",
  "last_input": "마지막 입력: 없음",
  "console_access": false,
  "saved_at": "2026-12-24 16:00:00"
}
```

## 규칙
- `mode`는 항상 `simulation_only`입니다.
- `console_access`는 항상 `false`입니다.
- 기록은 휴대폰 내부 SharedPreferences에 저장합니다.
- 네트워크 전송, Switch 명령, 파일 주입, 펌웨어 쓰기 기능은 없습니다.
