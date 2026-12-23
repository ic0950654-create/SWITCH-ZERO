# 부팅 보안 조사

## 핵심 질문
순정 Mariko 기반 Switch V2에서 모드칩이나 메인보드 개조 없이 소프트웨어만으로 사용자 지정 부트로더를 실행할 수 있는가?

## 공개 자료에서 확인된 사실
- RCM은 Mariko에서도 존재하는 정상적인 복구 모드입니다. 다만 RCM이 존재한다는 사실과 RCM을 통해 임의 코드를 실행할 수 있다는 것은 다릅니다.
- NH Switch Guide는 Tegra X1+ (Mariko)의 BootROM이 새로 설계되었고, 기존 fusee-gelee 취약점이 적용되지 않는다고 설명합니다.
- NH Switch Guide의 현재 기기 분류에서는 Mariko/V2가 소프트웨어만으로 부팅 체인을 장악하는 일반 경로를 제공하지 않으며, 모드칩 경로를 구분합니다.
- Switchroot FAQ는 Mariko에서 Android/Linux 실행 자체는 가능하지만 모드칩이 필요하다고 명시합니다.

## 현재 판단
- 초기 Erista V1에서 알려진 RCM 취약점은 Mariko V2에 그대로 적용되지 않습니다.
- SD 카드는 저장 매체일 뿐, 그 자체로 BootROM 검증을 통과하거나 사용자 지정 코드를 실행시키지 않습니다.
- 현재 조사한 공개 자료에서는 순정 V2·무모드칩 상태에서 재현 가능한 Android 부팅 경로를 확인하지 못했습니다.
- 이는 영구적으로 불가능하다는 수학적 증명이 아니라, 현재 공개적으로 검증된 방법이 확인되지 않았다는 뜻입니다.

## 펌웨어 23.6.0과의 관계
기존 RCM 취약점의 적용 여부는 단순히 시스템 메뉴의 펌웨어 숫자만으로 결정되지 않습니다. Mariko의 BootROM 차이는 하드웨어 세대의 차이입니다. 따라서 23.6.0이라는 숫자만으로 새로운 취약점이나 우회 가능성을 추정하지 않습니다. 이 펌웨어에서 별도의 재현 가능한 소프트웨어 진입점이 확인되기 전까지 상태는 '미확인'입니다.

## 조사 원칙
1. 제조사·프로젝트 문서와 재현 가능한 공개 연구를 우선합니다.
2. 취약점 존재 여부와 실제 기기에서의 실행 가능성을 구분합니다.
3. 추측을 사실처럼 기록하지 않습니다.
4. 사용자 소유 기기에서 데이터 손실을 유발할 수 있는 변경은 사전 백업과 명확한 승인 없이는 수행하지 않습니다.
5. 보호 기능을 무력화하는 익스플로잇 구현·배포 대신 공개 자료의 기술적 범위와 방어적 분석을 기록합니다.

## 미해결 항목
- Mariko BootROM 이후의 부팅 체인에 대해 공개적으로 검증 가능한 기술 자료 수집
- 펌웨어 23.6.0의 공식 변경 내역과 부팅 관련 영향 확인
- 순정 V2에서 모드칩 없이 동작한다고 주장하는 사례의 독립적인 재현 여부 확인

## 참고 자료
- NH Switch Guide — RCM: https://switch.hacks.guide/user_guide/rcm/
- NH Switch Guide — Getting Started / 기기 세대 및 취약성 구분: https://switch.hacks.guide/user_guide/getting_started/
- NH Switch Guide — Modchips: https://switch.hacks.guide/user_guide/modchip/
- NVIDIA Tegra RCM 보안 공지: https://nvidia.custhelp.com/app/answers/detail/a_id/4660/
