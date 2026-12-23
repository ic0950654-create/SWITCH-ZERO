# Mariko 하드웨어 및 부팅 구조 분석

## 대상
Nintendo Switch V2 배터리 개선판. 사용자가 제공한 기종 정보는 HAC-001(-01)이며, Mariko / Tegra X1+ 계열입니다.

## 공개 자료에서 확인된 하드웨어 세대 차이
- V2 배터리 개선판은 초기 V1(Erista)과 다른 Tegra X1+ (Mariko, T210B01 계열)를 사용합니다.
- Mariko에는 새 BootROM이 적용되어 초기 Erista에서 알려진 fusee-gelee RCM 취약점이 적용되지 않습니다.
- RCM 복구 모드 자체가 존재하는 것과 RCM을 통해 임의 코드를 실행할 수 있는 것은 서로 다른 문제입니다.
- Switchroot FAQ는 Mariko 기기에서 Android/Linux를 실행할 수 있지만 모드칩이 필요하다고 안내합니다.

## 부팅 구성요소의 역할

### 1. BootROM
- Tegra SoC 내부의 최초 부팅 코드입니다.
- 전원 인가 후 가장 먼저 실행되는 신뢰 기반이며, 내부 ROM이므로 SD 카드의 파일로 교체할 수 없습니다.
- 공개 SwitchBrew 문서에 따르면 BootROM은 eMMC의 boot 파티션에 있는 BCT 정보를 읽고, 지정된 부트로더 정보를 바탕으로 다음 단계를 검증·실행합니다.
- BootROM의 내부 코드와 검증 정책은 펌웨어 업데이트 파일을 SD 카드에 복사하는 것만으로 변경되지 않습니다.

### 2. BCT (Boot Configuration Table)
- Tegra 부팅 시 필요한 설정과 부트로더 위치·크기·진입 정보 등을 담는 데이터 구조입니다.
- Switch에서는 BCT가 eMMC의 boot partition 0에 저장되며, 일반 부팅 및 복구용 복사본이 존재합니다.
- BootROM은 적절한 BCT를 읽고 IRAM에 복사합니다.
- Erista와 Mariko의 BCT 서명·암호화 형식에는 차이가 있습니다. SwitchBrew는 Mariko BCT가 서명 및 암호화된다고 기록합니다.
- BCT는 단순한 SD 카드 설정 파일이 아닙니다.

### 3. Package1
- eMMC의 boot 파티션에 설치되는 초기 부팅 패키지입니다.
- 공개 SwitchBrew 설명에서 Package1은 초기 단계의 Package1ldr와 암호화된 PK11 후속 구성요소를 포함합니다.
- BootROM이 BCT에 기록된 정보에 따라 Package1을 검증·로드한 뒤 다음 부팅 단계로 제어를 넘깁니다.
- Package1 내부에는 후속 부트로더 및 보안 모니터와 관련된 코드가 포함됩니다.

### 4. Package2
- eMMC의 BCPKG2 파티션에 저장되는 시스템 패키지입니다.
- SwitchBrew 문서에 따르면 Horizon OS 커널과 기본 시스템 모듈(KIP)을 포함합니다.
- Package2는 서명 및 암호화된 형식으로 저장되며, TrustZone 측 키 관리와 연결됩니다.
- 따라서 Package2를 바꾸는 문제는 BootROM의 최초 실행 경로를 바꾸는 문제와 동일하지 않습니다.

## 개략적인 부팅 흐름
전원 인가 → SoC 내부 BootROM → eMMC의 BCT 확인 → Package1 단계 → 보안 모니터/후속 부트로더 → Package2 로드 → Horizon OS 커널 및 시스템 모듈

이 흐름은 공개 문서를 바탕으로 한 개념도이며, Mariko 내부 세부 구현의 모든 단계를 나타내는 완전한 회로·실행 명세는 아닙니다.

## 프로젝트에 미치는 영향
1. SD 카드는 Android 이미지와 부팅 관련 파일을 보관할 수 있지만, 그 자체로 SoC 내부 BootROM을 대체하지 않습니다.
2. Android 포팅이 존재하더라도 실행을 시작할 수 있는 신뢰된 부팅 진입 경로가 필요합니다.
3. Mariko에서 기존 Erista RCM 취약점에 의존하는 방법은 대상 조건에 맞지 않습니다.
4. 모드칩 없는 부팅 경로가 공개적으로 검증되기 전에는 SD 카드 파티션 변경이나 실기기 설치를 진행하지 않습니다.
5. Android 커널·드라이버 조사와 부팅 진입 가능성 연구는 별도 트랙으로 관리합니다.

## 현재 판단
- BootROM/BCT/Package1/Package2의 역할: 공개 문서 기준 기초 조사 완료
- Mariko에서 Erista의 기존 RCM 취약점 재사용: 불가한 것으로 알려짐
- 순정 Mariko V2에서 모드칩 없이 Android를 부팅하는 공개 재현 경로: 현재 확인되지 않음
- 23.6.0에서 새로운 소프트웨어 전용 부팅 경로가 존재하는지: 미확인

## 참고 자료
- SwitchBrew — BCT: https://switchbrew.org/wiki/BCT
- SwitchBrew — Package1: https://www.switchbrew.org/wiki/Package1
- SwitchBrew — Package2: https://www.switchbrew.org/wiki/Package2
- SwitchBrew — Memory layout / IRAM: https://switchbrew.org/wiki/Memory_layout
- NH Switch Guide — RCM: https://switch.hacks.guide/user_guide/rcm/
- Switchroot FAQ: https://wiki.switchroot.org/wiki/faq
