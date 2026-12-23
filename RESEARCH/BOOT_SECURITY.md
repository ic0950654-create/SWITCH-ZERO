# 부팅 보안 조사

## 핵심 질문
순정 Mariko 기반 Switch V2에서 모드칩이나 메인보드 개조 없이 소프트웨어만으로 사용자 지정 코드를 실행하고 Android 부팅을 시작할 수 있는가?

## 공개 자료에서 확인된 사실
- RCM은 Mariko에서도 존재하는 정상적인 복구 모드입니다. 다만 RCM이 존재한다는 사실과 RCM을 통해 임의 코드를 실행할 수 있다는 것은 다릅니다.
- NH Switch Guide는 Mariko의 하드웨어 부팅 보안이 초기 Erista와 다르며, 기존 fusee-gelee 취약점이 적용되지 않는다고 설명합니다.
- Switchroot FAQ는 Mariko에서 Android/Linux 실행 자체는 가능하지만 모드칩이 필요하다고 안내합니다.
- 2026-12-09 공개된 독립 PROJECT ZERO Mariko 연구는 HOS 23.0.1을 중심으로 Web Auth Applet, 브라우저/WebKit, USB/MTP 및 Horizon 인터페이스 등을 조사했지만, 재현 가능한 sandbox escape, 권한 상승, native code execution 또는 완전한 software-only jailbreak를 입증하지 못했다고 보고합니다.
- 별도 공개 조사 자료도 Mariko에서 재현 가능한 무모드칩 소프트웨어 부팅 경로가 공개적으로 확인되지 않았다고 기록합니다.

## 다른 연구와 우리 기기의 차이
- 외부 PROJECT ZERO 연구의 주요 기준은 HOS 23.0.1입니다.
- 우리 프로젝트의 사용자가 제공한 기준은 HOS 23.6.0입니다.
- 따라서 외부 연구 결과를 23.6.0에 대한 직접 테스트 결과로 간주하지 않습니다.
- 외부 연구는 연구 방향과 공개 근거의 참고 자료이며, 우리 기기에서 동일 결과가 재현되었다는 뜻은 아닙니다.

## 현재 판단
- 초기 Erista V1에서 알려진 RCM 취약점은 Mariko V2에 그대로 적용되지 않습니다.
- SD 카드는 저장 매체일 뿐, 그 자체로 BootROM 검증을 통과하거나 사용자 지정 코드를 실행시키지 않습니다.
- 현재 조사한 공개 자료에서는 순정 V2·무모드칩 상태에서 재현 가능한 Android 부팅 경로를 확인하지 못했습니다.
- 이는 영구적으로 불가능하다는 증명이 아니라, 공개적으로 검증된 방법이 확인되지 않았다는 뜻입니다.

## 펌웨어 23.6.0과의 관계
기존 RCM 취약점의 적용 여부는 단순히 시스템 메뉴의 펌웨어 숫자만으로 결정되지 않습니다. Mariko의 BootROM 차이는 하드웨어 세대의 차이입니다. 23.6.0이라는 숫자만으로 새로운 취약점이나 우회 가능성을 추정하지 않습니다. 이 펌웨어에서 별도의 재현 가능한 소프트웨어 진입점이 확인되기 전까지 상태는 '미확인'입니다.

## 조사 원칙
1. 제조사·프로젝트 문서와 재현 가능한 공개 연구를 우선합니다.
2. 취약점 존재 여부와 실제 기기에서의 실행 가능성을 구분합니다.
3. 추측을 사실처럼 기록하지 않습니다.
4. 사용자 소유 기기에서 데이터 손실을 유발할 수 있는 변경은 사전 백업과 명확한 승인 없이는 수행하지 않습니다.
5. 보호 기능을 무력화하는 익스플로잇 구현·배포 대신 공개 자료의 기술적 범위와 방어적 분석을 기록합니다.

## 다음 조사
- HOS 23.0.1을 기준으로 한 외부 연구와 HOS 23.6.0의 공개 시스템 변경점 차이를 비교
- 23.6.0 대상의 독립적인 Mariko 재현 자료가 공개되는지 추적
- Android 포팅 호환성과 부팅 진입 문제를 별도 트랙으로 유지

## 참고 자료
- NH Switch Guide — RCM: https://switch.hacks.guide/user_guide/rcm/
- NH Switch Guide — FAQ: https://switch.hacks.guide/faq.html
- Switchroot FAQ: https://wiki.switchroot.org/wiki/faq
- PROJECT ZERO Mariko 연구 저장소: https://github.com/KriskoAdam/project-zero-switch-mariko
- PROJECT ZERO 연구 상태 보고: https://project-zero-research.vercel.app/en/research
- Mariko 23.0.1 공개 연구 triage: https://github.com/KriskoAdam/project-zero-switch-mariko/issues/5
- Switch OLED / Mariko 공개 진입점 조사: https://github.com/Tirexisso1010o/TX10LED


## 가상 인증 통과 모델 — SWITCH-ZERO Virtual Secure Boot

### 사용자 제안
실제 보안 검사를 해제하는 대신, 인증 과정을 가상으로 통과시킨 뒤 다음 부팅 단계로 넘어가는 흐름을 구상했습니다.

### 기술적 구분
- PC 내부의 시뮬레이터가 가상 입력을 `trusted`로 표시하는 것은 가능합니다.
- 이 가상 표시는 실제 Mariko BootROM, 퓨즈 기반 신뢰, BCT 서명 검증 또는 Package1 인증을 통과시키지 않습니다.
- Mariko BCT는 서명 및 암호화 구조를 사용하고, Mariko Package1은 서명·암호화된 형식입니다. 따라서 설치 프로그램이 자체적으로 '통과'라고 표시하는 것만으로 실제 하드웨어 신뢰 경계가 바뀌지 않습니다.
- 실제 콘솔에 가짜 인증 결과를 전달하거나 검증을 우회하는 기능은 이 프로젝트 범위에 포함하지 않습니다.

### 호스트 전용 구현
`TOOLS/virtual-secure-boot/`에 합성 시나리오 기반 모델을 추가했습니다.
- BootROM 모델 → Package1 모델 → handoff 모델의 추상 상태 전이
- 각 단계는 `trusted`, `rejected`, `unknown` 중 하나로 표현
- 거부 또는 정보 부족이면 Android 설치 모델은 fail-closed로 차단
- 모든 단계가 가상 성공이어도 결과는 `simulated_ready`이며, 실제 기기 부팅 성공을 의미하지 않음
- 콘솔 USB/eMMC 통신, 실제 키·서명 검증, 펌웨어 수정 기능은 없음

### 증거 수준 및 한계
- 공개 문서에 기반한 부팅 구성요소의 역할: 문서 조사
- 시뮬레이터 상태 전이: 호스트 전용 개념 모델
- 실제 Mariko에서 가상 인증을 받아들이게 할 방법: 확인되지 않음
- 실제 기기 테스트: 수행하지 않음

### 참고 자료
- SwitchBrew — BCT: https://switchbrew.org/wiki/BCT
- SwitchBrew — Package1: https://switchbrew.org/wiki/Package1
