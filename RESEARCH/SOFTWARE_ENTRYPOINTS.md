# 소프트웨어 기반 진입 방식 및 공개 소스코드 분석

## 조사 목적
USB 장치에 한정하지 않고, Nintendo Switch에서 소프트웨어·브라우저·네트워크·절전 복귀 기능을 이용해 homebrew 또는 사용자 코드를 실행했던 공개 사례와 소스코드를 분석합니다. 목표 기기는 순정 Switch V2 / Mariko, HOS 23.6.0이며, 구형 Erista 또는 구형 펌웨어 결과를 Mariko에 전용하지 않습니다.

## 핵심 결론
공개된 소프트웨어 진입 사례는 존재하지만, 확인된 구현은 구형 펌웨어 또는 Erista 계열에 한정됩니다. 현재 조사한 공개 자료에서는 순정 Mariko V2 / HOS 23.6.0에서 재현 가능한 소프트웨어 전용 실행 경로를 확인하지 못했습니다.

## 사례 1 — PegaSwitch (브라우저/WebKit 기반)
저장소: https://github.com/reswitched/pegaswitch

### 구조
- 호스트 컴퓨터가 DNS와 HTTP 서비스를 제공하는 구조입니다.
- 콘솔의 Wi-Fi 인증/캡티브 포털 브라우저가 호스트가 제공하는 콘텐츠에 접근합니다.
- 브라우저 취약점과 JavaScript 기반 실행 환경을 이용하는 구형 펌웨어용 exploit toolkit입니다.
- PegaScape는 PegaSwitch 스크립트와 Nereba/Caffeine/HBL 등을 편리하게 선택하는 프런트엔드입니다.

### 실제 소스코드에서 확인한 구성
- `start.js`: DNS 응답, HTTP 라우팅, 브라우저 사용자 에이전트별 JavaScript 전달, 로그 및 캐시 수집 등을 담당합니다.
- `exploit/sploitcore.js`: 브라우저 exploit이 제공하는 메모리 누출/접근 primitive를 바탕으로 주소 탐색, 메모리 읽기·쓰기 추상화, IPC 메시지 구성 등의 공통 기능을 묶습니다.
- `usefulscripts/SetupNew.js`: 시스템 설정 서비스 인터페이스를 이용하는 구형 환경용 설정 작업을 포함합니다.

### 기술적 의미
이 사례의 중요한 아이디어는 '외부 장치가 직접 부팅을 바꾸는 것'이 아니라, 정상적으로 접근 가능한 브라우저 앱렛을 초기 진입점으로 삼고, 그 프로세스 안에서 더 높은 권한의 실행 경로가 성립하는지를 단계적으로 연구했다는 점입니다.

### 적용 한계
- 저장소와 문서는 구형 Switch 펌웨어 시대의 구현입니다.
- PegaScape 공개 안내는 특정 구형 버전(1.0.0–3.0.0 및 4.0.1–4.1.0)을 대상으로 합니다.
- Mariko V2 / HOS 23.6.0에 대한 호환성 증거가 아닙니다.
- 이 코드를 그대로 실행하거나 현재 기기에 맞춰 exploit chain으로 이식할 수 있다고 가정하지 않습니다.

## 사례 2 — Deja Vu / Caffeine / Nereba (warmboot 계열)
참고: https://switch.homebrew.guide/hacking/caffeine/pegascape/

### 구조
- 브라우저 또는 앱렛에서 시작해 구형 펌웨어의 warmboot/절전 복귀 흐름을 이용하는 소프트웨어 진입 계열입니다.
- Nereba와 Caffeine은 Deja Vu 계열 아이디어의 특정 펌웨어 구현으로 알려져 있습니다.
- PegaScape는 이러한 기존 진입점의 사용을 편리하게 연결하는 프런트엔드입니다.

### 기술적 의미
USB 연결이나 모드칩 설치 없이도 소프트웨어만으로 시스템의 부팅 전환 경로에 접근했던 역사적 사례라는 점에서 참고 가치가 있습니다.

### 적용 한계
- 공개 구현은 오래된 펌웨어 범위에 한정됩니다.
- 이후 펌웨어에서 수정된 것으로 문서화되어 있습니다.
- 구형 Erista용 warmboot 결과를 Mariko BootROM/보안 구조와 동일시할 수 없습니다.
- HOS 23.6.0 순정 Mariko에서 작동한다는 근거는 없습니다.

## 사례 3 — Fusée Gelée / RCM (BootROM 계열)
참고: https://switch.hacks.guide/user_guide/rcm/

### 구조
- RCM은 복구 모드이며, Fusée Gelée는 초기 Erista 기기의 USB 복구 처리 경로에서 발견된 BootROM 취약점입니다.
- 외부 호스트는 취약점이 성립하는 기기에 페이로드를 전송합니다.

### 적용 한계
- Mariko V2에는 해당 취약점이 하드웨어 차원에서 패치된 것으로 알려져 있습니다.
- RCM 모드 진입이나 USB 장치 인식만으로 임의 코드 실행이 되지 않습니다.
- 따라서 본 프로젝트의 순정 V2 목표에 대한 해결책이 아닙니다.

## 사례 4 — PROJECT ZERO Mariko 연구
저장소: https://github.com/KriskoAdam/project-zero-switch-mariko

### 조사한 표면
- Wi-Fi Web Auth Applet 및 브라우저 런타임
- USB/MTP
- Horizon OS 인터페이스
- BrowserDll 및 openWeb 바이너리 비교
- 정적 분석, AArch64 disassembly, 테스트용 파서/호환성 도구

### 현재 공개 결과
- 실기기 앱렛 및 MTP 관찰은 제한된 동작 확인이며 exploit 입증이 아닙니다.
- BrowserDll 비교에서 일부 조건부 메모리 관리 패턴 등 후속 검토 후보가 보고되었지만, 공격자 제어 입력 경로와 실제 보안 영향은 확립되지 않았습니다.
- 호스트 측 AArch64 호환성 도구는 일부 모듈의 매핑·링크 검증에 한정되며, Horizon 실행이나 콘솔 탈옥을 수행하지 않습니다.
- 저장소 상태는 재현 가능한 취약점 또는 software-only jailbreak가 아직 입증되지 않았다고 명시합니다.

## SWITCH-ZERO 적용 평가

| 연구 계열 | 역사적으로 가능한 진입 | Mariko V2 / HOS 23.6.0 적용 근거 | 프로젝트 가치 |
|---|---|---|---|
| PegaSwitch/WebKit | 구형 펌웨어 브라우저 진입 | 확인되지 않음 | 앱렛 진입 구조 및 브라우저 런타임 분석 참고 |
| Deja Vu/Caffeine | 구형 warmboot 흐름 | 확인되지 않음 | 부팅 전환 구조의 역사적 참고 |
| Fusée Gelée/RCM | 패치되지 않은 Erista BootROM | Mariko에서 적용 불가 | RCM과 BootROM 취약점의 차이 이해 |
| PROJECT ZERO | Mariko의 앱렛·서비스·브라우저 표면 연구 | 직접 대상 연구지만 현재까지 실행 체인 미입증; 주 기준 펌웨어는 HOS 23.0.1 | 현재 가장 직접적인 연구 참고 자료 |

## 분석 원칙 및 다음 단계
1. 구형 펌웨어 exploit 코드는 구조와 역사적 진입점 이해에만 사용합니다.
2. 특정 exploit의 존재, 앱렛 접근 가능성, 브라우저 충돌, native code execution, 권한 상승, 완전한 부팅 체인을 서로 구분합니다.
3. HOS 23.0.1 또는 23.5.0의 분석 결과를 사용자 기기의 HOS 23.6.0 결과로 간주하지 않습니다.
4. 다음에는 공개 Mariko 연구의 정적 분석 도구·테스트·증거 자료를 검토하고, 이미 조사된 항목은 반복하지 않습니다.
5. 사용자의 실기기에서는 exploit 실행, 시스템 업데이트, 파티션 변경을 수행하지 않습니다.

## 참고 자료
- PegaSwitch source: https://github.com/reswitched/pegaswitch
- PegaScape frontend: https://github.com/noahc3/PegaScape
- Homebrew Guide — Caffeine/PegaScape: https://switch.homebrew.guide/hacking/caffeine/pegascape/
- Homebrew Guide — exploit overview: https://github.com/noahc3/Homebrew-Guide
- NH Switch Guide — RCM: https://switch.hacks.guide/user_guide/rcm/
- PROJECT ZERO Mariko research: https://github.com/KriskoAdam/project-zero-switch-mariko
- PROJECT ZERO BrowserDll report: https://github.com/KriskoAdam/project-zero-switch-mariko/blob/main/reports/2026-12-04-browserdll-progress-report.md

## 조사 상태
공개 저장소 소스 일부 및 공개 보고서의 구조 분석 완료. 구형 PegaSwitch 코드에서 DNS/HTTP 전달 계층과 브라우저 exploit 공통 프레임워크의 역할을 확인했습니다. Mariko V2 / HOS 23.6.0에서 작동하는 진입점이나 exploit chain을 발견한 것은 아닙니다.
