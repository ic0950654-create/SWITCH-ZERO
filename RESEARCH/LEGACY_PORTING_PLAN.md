# 구형 진입 코드의 단계적 재사용 계획

## 목표
PegaSwitch 등 구형 Switch 소프트웨어 진입 프로젝트를 통째로 복사하거나 exploit chain을 그대로 이식하지 않습니다. 재사용 가능한 일반 코드와 연구 방법을 분리하고, Mariko/HOS 23.6.0에 맞는 비침해적 호환성 분석부터 단계적으로 진행합니다.

## 근거
- PegaSwitch는 구형 WebKit 기반 브라우저 취약점을 이용하는 개발자용 exploit toolkit이며, 공개 안내상 1.0.0–3.0.0 대상입니다.
- PegaSwitch 저장소는 2021-09-21 archived/read-only 상태입니다.
- Mariko 공개 연구는 Web Auth Applet, BrowserDll/openWeb, USB/MTP, Horizon 서비스 및 host-side 바이너리 분석을 조사했지만, 현재까지 재현 가능한 stock-to-homebrew 체인을 입증하지 못했습니다.
- 구형 버전에서 동작한 exploit의 존재는 Mariko 23.6.0 호환성 증거가 아닙니다.

## 단계별 작업

### 1단계 — 코드 분리 및 의존성 목록화
재사용 후보:
- DNS/HTTP 서버 구조와 요청 라우팅
- 로그, 테스트 fixture, 소스맵 처리
- 버전/기기 정보 표시 UI
- 바이너리 메타데이터 파서와 정적 분석 자동화

이식 대상으로 삼지 않을 부분:
- 브라우저 메모리 손상 primitive
- 주소 누출 및 임의 메모리 읽기/쓰기 체인
- 권한 상승, 커널 exploit, BootROM 우회 구현

완료 기준: 일반 서버·분석 도구와 구형 exploit 전용 코드를 명확히 분리하고 의존성/라이선스 목록을 기록합니다.

### 2단계 — 안전한 호환성 진단기
- 로컬 테스트 환경에서만 동작하는 HTTP/DNS 진단 서버 설계
- 콘솔에서 전달되는 요청의 일반 헤더·프로토콜 메타데이터를 기록
- 실제 exploit payload는 제공하지 않고 정적 안내/상태 페이지 제공
- 테스트는 mock request 및 synthetic fixture로 수행

완료 기준: 테스트 fixture에서 요청 분류와 로그가 재현되며, 실제 기기의 보안 경계를 변경하지 않습니다.

### 3단계 — 펌웨어별 정적 비교
- HOS 버전·모듈 식별 정보·해시·파일 형식 메타데이터 비교
- BrowserDll/openWeb 및 관련 앱렛의 공개 변경 이력 확인
- 23.0.1, 23.5.0 등 다른 버전의 관찰 결과를 23.6.0에 자동 전이하지 않음
- 의심 코드 패턴은 '후보'로만 기록하고, 도달 가능성·런타임 영향·보안 영향이 확인되지 않으면 취약점으로 부르지 않음

완료 기준: 입력 fixture와 결과 JSON/Markdown 보고서가 반복 실행 가능해야 합니다.

### 4단계 — Mariko 23.6.0에 대한 증거 검토
- 공개 자료가 정확히 Mariko/T210B01 및 HOS 23.6.0을 대상으로 하는지 확인
- 실기기 관찰, 정적 분석, 합성 테스트를 서로 다른 증거 등급으로 기록
- exploit 실행이나 파티션/시스템 변경 없이 읽기 전용 관찰만 수행

완료 기준: 각 주장에 출처, 버전, 증거 종류, 재현 여부, 불확실성을 명시합니다.

## 현재 진행 상태
- [x] PegaSwitch의 DNS/HTTP 전달 계층과 exploit 프레임워크 구성 역할 확인
- [x] PegaSwitch가 구형 WebKit 기반 펌웨어 대상임을 확인
- [x] Mariko 연구에서 BrowserDll/openWeb, Applet, USB/MTP 및 정적 분석이 다뤄지는 점 확인
- [ ] 일반 서버/로그 코드와 exploit 전용 코드의 전체 의존성 맵 작성 (PegaSwitch 전체 의존성 검토는 남음)
- [x] mock fixture 기반의 안전한 호환성 진단기 작성 (127.0.0.1 전용 HTTP 진단기 및 4개 테스트 통과)
- [ ] HOS 23.6.0에 대한 공개 artifact/변경점 목록 검증
- [x] 버전별 메타데이터 비교 보고서 도구 작성 (JSON/Markdown 출력, synthetic fixture 2개, unittest 4개 추가)
- [ ] 실제 HOS 버전별 공식/허가된 구성요소 메타데이터 수집 및 출처 검증

## 제한 및 주의
이 문서는 구형 exploit을 현재 Mariko에서 작동하도록 보안 우회 체인으로 변환하는 구현 지침이 아닙니다. 사용자 소유 기기의 보안을 존중하고, 안전한 코드 재사용·정적 분석·합성 테스트·읽기 전용 호환성 조사에 한정합니다.

## 참고 자료
- PegaSwitch repository: https://github.com/reswitched/pegaswitch
- PegaSwitch setup/compatibility notes: https://reswitched.github.io/Pegaswitch/
- PROJECT ZERO Mariko repository: https://github.com/KriskoAdam/project-zero-switch-mariko
- PROJECT ZERO Mariko research overview: https://project-zero-research.vercel.app/en/research
