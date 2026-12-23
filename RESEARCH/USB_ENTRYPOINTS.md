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


## 종료 직전 USB 통신 가설 (신규 조사 트랙)

### 가설
종료 요청 이후 USB 물리 링크 또는 컨트롤러가 잠시 살아 있을 수 있다는 가능성을 개념적으로 검토합니다. 이 가능성만으로는 명령 실행이나 부팅 진입이 성립하지 않습니다.

### 반드시 분리할 단계
1. **링크/전송 가능성**: USB 물리 연결과 데이터 전송이 가능한가?
2. **수신 경로**: 해당 시점에 살아 있는 USB 드라이버 또는 프로토콜 처리기가 데이터를 받는가?
3. **명령 처리**: 데이터가 단순 저장/폐기되는가, 아니면 허가된 명령 처리기가 존재하는가?
4. **실행 권한**: 명령 처리기가 임의 코드를 실행할 권한을 갖는가?
5. **부팅 신뢰 체인**: 실행 코드가 Android 커널을 시작할 수 있는 신뢰된 부팅 경로와 연결되는가?

앞 단계의 성공은 뒤 단계의 성공을 의미하지 않습니다. 특히 OS 종료 중 USB 링크가 유지되는 것과 BootROM이 외부 데이터를 실행하는 것은 전혀 다른 문제입니다.

### 공개 근거에서 확인되는 점
- 공개된 RCM 설명은 Switch가 RCM에 들어간 경우 USB device로 동작하고, RCM 명령은 인증/서명 검증의 보호를 받는다고 설명합니다. 이는 일반적인 OS 종료 중 USB가 임의 명령 실행 창구가 된다는 증거가 아닙니다. (NH Switch/NVIDIA 공개 취약점 분석 자료; Gistre의 부팅 과정 해설)
- Atmosphère의 Mariko 관련 공개 변경 기록은 fusee가 올바른 키와 bootloader context에서 로드될 때 Mariko를 지원하지만, 그 상태로 진입하는 방법을 제공하지 않는다고 명시합니다.
- 따라서 '종료 직전 USB 명령 전송'은 현재 확인된 진입점이 아니라 검증되지 않은 연구 가설로 분류합니다.

### 안전한 검토 방법
- `TOOLS/usb-shutdown-model/`의 호스트 전용 개념 모델로 상태를 분리합니다.
- 이 모델은 실제 Switch USB 컨트롤러, HOS 종료 순서, USB descriptor, RCM 명령을 재현하지 않습니다.
- 실제 콘솔에 장치를 연결하거나 종료 타이밍을 조작하지 않습니다.
- 모델 테스트 통과는 모델 내부 논리만 확인하며, 실기기 동작이나 취약점의 증거가 아닙니다.

### 현재 판정
**상태: 가설 등록 / 실기기 근거 없음.** 종료 중 USB 전송이 가능한지, 명령 처리기가 남아 있는지, 코드 실행이 가능한지 모두 HOS 23.6.0 실기기에서 확인되지 않았습니다. 순정 Mariko의 보안 부팅을 통과할 수 있는 경로도 확인되지 않았습니다.
