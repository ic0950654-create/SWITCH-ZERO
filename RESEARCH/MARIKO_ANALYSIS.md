# Mariko 하드웨어 분석

## 대상
Nintendo Switch V2 배터리 개선판. 사용자가 제공한 기종 정보는 HAC-001(-01)이며, Mariko / Tegra X1+ 계열입니다.

## 공개 자료에서 확인된 사실
- V2 배터리 개선판은 초기 V1과 다른 Tegra X1+ (Mariko, T210B01 계열)를 사용합니다.
- NH Switch Guide는 Mariko 모델에 새 BootROM이 적용되었으며, 초기 Erista에서 알려진 fusee-gelee RCM 취약점이 적용되지 않는다고 설명합니다.
- RCM 복구 모드 자체는 남아 있지만, 취약점 기반의 임의 코드 실행 경로와는 다릅니다.
- Mariko 기기에서 Switchroot Android 구동은 가능하지만, Switchroot FAQ는 모드칩이 필요하다고 안내합니다.

## 프로젝트에 미치는 영향
Android 포팅 가능성과 순정 무모드칩 부팅 가능성을 별도 트랙으로 관리합니다.
1. Android 커널·드라이버·기기 지원은 기존 Switchroot 자료를 기준으로 조사할 수 있습니다.
2. Android 이미지가 준비되어도 이를 실행할 부팅 진입 경로가 없으면 기기에서 시작할 수 없습니다.
3. SD 카드 파티션 작업은 부팅 진입 방법이 확인되기 전까지 보류합니다.

## 추가 조사 항목
- Tegra X1 Erista와 T210B01 Mariko의 공개 하드웨어 차이
- 부팅 ROM → 후속 부트로더 → 커널로 이어지는 공개 부팅 구조
- 화면, 오디오, Wi-Fi, Bluetooth, Joy-Con 및 도킹 지원 현황
- Android 포팅에 필요한 커널, device tree, 펌웨어 및 vendor 구성요소

## 주의
정확한 보드 리비전과 부품 구성은 기기별로 확인해야 합니다. 본체를 분해하거나 측정하지 않은 상태에서 세부 부품을 확정하지 않습니다.

## 참고 자료
- NH Switch Guide — Getting Started: https://switch.hacks.guide/user_guide/getting_started/
- NH Switch Guide — RCM: https://switch.hacks.guide/user_guide/rcm/
- Switchroot FAQ: https://wiki.switchroot.org/wiki/faq
