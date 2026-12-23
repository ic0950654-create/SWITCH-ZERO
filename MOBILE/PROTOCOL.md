# Mobile Companion 상태 프로토콜

휴대폰 앱에서 PC의 호스트 전용 테스트 수신기로 보내는 상태 정보의 최소 형식입니다.

```json
{
  "app": "SWITCH-ZERO-Mobile",
  "mode": "simulation_only",
  "controller_connected": true,
  "controller_name": "Android InputDevice label",
  "last_input": "KEYCODE_BUTTON_A",
  "console_access": false
}
```

## 규칙
- `mode`는 항상 `simulation_only`입니다.
- `console_access`는 항상 `false`입니다.
- 비밀번호, 인증 토큰, Nintendo 계정 정보, 기기 식별번호는 보내지 않습니다.
- PC 수신기는 이 데이터를 명령으로 해석하지 않고 기록·표시만 해야 합니다.
