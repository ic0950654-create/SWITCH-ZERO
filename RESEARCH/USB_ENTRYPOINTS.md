# USB 기반 진입 장치 및 방식 분석

## 조사 목적
순정 Nintendo Switch V2 / Mariko (HAC-001(-01))에서 모드칩 없이 Android 실행을 시도하는 SWITCH-ZERO 목표와, 기존 USB 기반 Switch 진입 장치의 기술적 차이를 정리합니다.

## 요약 결론
USB 동글이나 USB 케이블은 대개 이미 존재하는 부팅 진입점에 페이로드를 전달하는 역할입니다. USB 장치가 Mariko BootROM 보안을 단독으로 무력화하는 범용 장치라는 근거는 확인되지 않았습니다. 공개 자료에서 순정 Mariko V2·무모드칩 상태로 USB만 연결해 재현 가능한 부팅 진입을 제공하는 장치는 확인하지 못했습니다.

## 비교

| 방식/장치 | USB의 역할 | 필요한 전제 | 순정 Mariko V2에서의 의미 |
|---|---|---|---|
| RCMloader ONE 계열 | 저장된 RCM 페이로드를 RCM 상태의 기기로 전달 | RCM 진입 및 페이로드 주입을 허용하는 취약한 BootROM | V2의 패치된 BootROM을 대체하지 못함 |
| TegraRcmGUI / OmniRCM | PC가 USB를 통해 RCM 페이로드 전송 | 호스트 PC, USB 연결, RCM 페이로드 주입 가능 상태 | 페이로드 전달 도구일 뿐, Mariko 취약점이 아님 |
| RCM Jig | 우측 Joy-Con 레일 핀 조합을 통해 RCM 진입 유도 | 기기가 RCM 진입 핀 조합을 지원 | RCM 모드 진입과 코드 실행은 별개. Mariko 보호를 우회하지 않음 |
| UDPIH | USB 장치 descriptor 처리 경로를 이용하는 Wii U 복구 취약점 및 관련 페이로드 | 주 대상은 Wii U 복구 메뉴; Switch용 페이로드는 별도 환경 전제 | 공개 설명에서 Switch Mariko 지원은 모드칩이 있는 환경에 해당. 순정 V2용 무모드칩 진입으로 볼 수 없음 |
| 모드칩 | 부팅 초기 단계에서 하드웨어 신호/타이밍을 조작해 부팅 검증 경로에 개입 | 내부 보드 설치 및 호환 펌웨어/배선 | 이번 프로젝트의 '무모드칩' 조건과 다름 |

## 핵심 기술 구분
1. **RCM 진입**: 복구 모드에 들어가는 것.
2. **페이로드 전달**: USB 동글/PC/휴대폰이 실행 이미지 데이터를 전송하는 것.
3. **취약점 악용 및 코드 실행**: BootROM 또는 OS의 보안 결함으로 보호 경계를 넘는 것.
4. **Android 부팅**: 실행 진입점 확보 이후에도 커널, DTB, 부트 이미지, vendor 드라이버, 저장장치 및 디스플레이 구성이 필요함.

이 네 단계는 서로 같은 작업이 아닙니다. USB 동글이 2단계를 자동화해도 3단계의 취약점이 없는 기기에서 3단계를 만들어 주지는 않습니다.

## 우리 기기 적용 판단
- 기기: Switch V2 배터리 개선판, Mariko, 시스템 버전 23.6.0 (사용자 제공 정보).
- RCMloader/PC injector: 기존 RCM 페이로드 전달 체계이므로 현재 목표의 해결책이 아닙니다.
- UDPIH: USB 기반이라는 점에서 연구 참고 가치는 있으나, Switch Mariko 페이로드의 전제조건을 확인하면 순정 V2 무모드칩 경로가 아닙니다.
- 따라서 USB 장치를 구매하거나 연결해 보는 것만으로 목표를 달성할 수 있다고 안내하지 않습니다.

## 추가 연구 방향
- USB 장치가 '페이로드 전달기'인지, '취약점 진입 장치'인지 먼저 분류합니다.
- Mariko/HOS 23.6.0에서 순정 상태로 접근 가능한 USB 프로토콜 처리 경로에 관한 공개·재현 가능한 연구가 있는지 추적합니다.
- USB/MTP/Web Auth Applet 등 OS 구동 이후의 표면과 BootROM 단계의 부팅 진입 문제를 혼동하지 않습니다.
- 사용자 본체의 시스템/파티션 변경이나 무검증 장치 연결은 하지 않습니다.

## 참고 자료
- NH Switch Guide — Sending a Payload: https://switch.hacks.guide/user_guide/rcm/sending_payload
- NH Switch Guide — Entering RCM: https://switch.hacks.guide/user_guide/rcm/entering_rcm
- NH Switch Guide — Modchips: https://switch.hacks.guide/user_guide/modchip
- ConsoleMods Wiki — RCM: https://consolemods.org/wiki/Rcm
- RCMloader ONE 개요: https://www.cheatslips.com/accessories/rcmloader
- UDPIH 및 Nintendo Switch Payload 설명: https://wiidatabase.de/udpih-und-udpih-nintendo-switch-payload-v2/

## 조사 상태
공개 문서 조사 완료. 실제 사용자 기기에서 테스트한 결과가 아니며, 23.6.0에서 새로운 USB 진입점이 없다는 증명도 아닙니다.
