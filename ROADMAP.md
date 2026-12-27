# 개발 로드맵

## 0단계 — 기준 정보 정리
- [x] 대상 기기와 목표 기록
- [x] 순정 상태 및 시스템 버전 기록
- [ ] 본체 설정 화면에서 모델 번호(HAC-001(-01)) 재확인
- [ ] SD 카드 용량·포맷·데이터 보존 상태 기록

## 1단계 — 공개 기술 조사
- [x] Erista와 Mariko의 기본 세대 차이 확인
- [x] RCM 진입 모드와 fusee-gelee 취약점의 차이 확인
- [x] Mariko BootROM에서 기존 RCM 취약점이 적용되지 않는다는 공개 자료 확인
- [x] Switchroot Android의 Mariko 지원 및 모드칩 전제조건 확인
- [x] 23.6.0 BootImagePackage 내부 Kernel/FS/Loader/PM 변경 기록
- [x] BootROM, BCT, Package1, Package2의 역할을 공개 문서 기준으로 정리
- [x] Mariko HOS 23.0.1 대상 독립 공개 연구의 현황 확인
- [x] RCMloader·PC 페이로드 주입기·RCM Jig·UDPIH 등 USB 기반 장치/방식 비교
- [x] PegaSwitch·Deja Vu/Caffeine·Fusée Gelée 등 소프트웨어 진입 방식의 공개 소스/구조 분석
- [x] 구형 진입 코드에서 재사용 가능한 일반 구성요소와 Mariko 이식 한계를 분리한 단계별 포팅 계획 작성
- [x] Android 10/11/14/15의 공식 Mariko 지원 범위와 커널·GPU·DTB·무선·입력·전원 구성요소를 공개 문서 기준으로 분류 (상세 매트릭스 작성; 소스 파일별 검증은 미완료)
- [x] SD 카드 번들 구조·manifest·파일 읽기 가능 여부를 검사하는 호스트 전용 preflight 도구 및 테스트 4개 추가 (실제 콘솔 실행/설치 기능 없음; Actions 검증 대기)

## 2단계 — 가능성 평가
- [x] 구형 코드에서 일반 HTTP 처리 아이디어를 분리해 loopback-only 진단기 구현 및 합성 테스트 4개 통과 (호스트 전용; 콘솔 미연결)
- [x] 펌웨어 구성요소 메타데이터 비교기와 합성 fixture 2개 및 unittest 4개 작성 (비교 로직의 합성 검증 4항목 확인; 저장소 unittest 미실행)
- [x] HOS 23.0.1 외부 연구와 HOS 23.6.0 공개 정적 분석 자료의 범위·한계 비교 (독립 실기기 검증 아님)
- [x] 23.6.0을 직접 대상으로 한 공개 정적 분석 자료 확인 (HTTP/USB 일부 경로; 취약점 미확인)
- [x] 23.5.0/23.6.0 공개 시스템 버전 NCA 식별자·퓨즈 수 비교 (공개 메타데이터 범위만)
- [x] Switchbrew 공개 변경 기록으로 23.5.0↔23.6.0 Kernel/FS/Loader/pm/USB/Browser/SSL 변경 범위 대조 (바이너리 전체 diff 아님)
- [ ] 파일별 NCA 인벤토리 차이 재현 및 구성요소별 변경 확인
- [ ] 모드칩 없는 순정 V2 부팅의 공개 재현 경로 여부 최종 검토
- [x] 종료 과정의 USB 연결·데이터 수신·명령 처리·실행 권한을 분리한 호스트 전용 개념 모델 추가 (실기기 측정 아님)
- [x] 확인된 사실·미확인 가설·제약조건 구분 기록
- [ ] 하드웨어 개조 없이 가능한 범위에 대한 진행/중단 판단
- [ ] USB 종료 모델의 unittest 실행 및 결과 기록
- [x] Virtual Secure Boot 호스트 전용 개념 모델 및 합성 성공/거부 시나리오 작성 (실제 인증 우회 아님)
- [x] Virtual Secure Boot 시뮬레이터와 Android 설치 dry-run 통합 테스트 8개 통과 (가져온 소스 스냅샷 기준 로컬 실행; GitHub Actions/실기기 미실행)
- [x] Android 패키지 메타데이터·SHA-256 검사기 추가 및 6개 테스트 케이스 작성 (동일 로직 로컬 테스트 6개 통과; 저장소 테스트 파일 자체 실행은 미확인)
- [x] 표시 이름 위장과 합성 신원 정책을 구분하는 호스트 전용 identity 검사기 및 테스트 5개 추가 (동일 로직 로컬 테스트 5개 통과; 실제 OS 검증 아님)
- [x] 동시 다중 경로 합성 부하·복구·보안 재검사 모델 추가 (호스트 전용; 테스트 7개 작성, 실행 미확인)
- [x] 다중 경로 진단을 Secure Installer Flow에 연결하고 진단 포함 시 설치 승인 없이 차단하도록 구성 (통합 테스트 2개 추가, 실행 미확인)
- [x] 일반 파일/별도 설치 관리자 패키지 전달 경로 비교 모델 추가 (호스트 전용, 테스트 8개 작성·실행 미확인)
- [x] 두 패키지 전달 경로 비교를 Secure Installer Flow에 연결하고 기존 부팅·artifact 검사 결과를 공통 게이트로 적용 (통합 테스트 3개 추가, 실행 미확인)

## 3단계 — 안전한 포팅 준비
- [x] Switchroot 개발자 문서가 지목한 커널·GPU·Device Tree·Android device tree·NX firmware 저장소 경로를 목록화 (정확한 Android 14/15 pinned commit 및 V2별 파일 매핑은 미완료; `ANDROID/SOURCE_REPOSITORY_MAP.md`)
- [x] Switchroot Android manifest 프로젝트 존재 확인 (프로젝트 ID 13548912; Android 14/15 manifest XML과 revision은 아직 미확인)
- [x] LineageOS 공식 nx_tab V2 문서에서 modin/Android 15 지원, 빌드 타깃 및 modchip 부팅 전제조건 확인 (순정 V2 부팅 경로가 아님)
- [x] 전체 LineageOS 22.2 빌드의 공식 PC 요구사항(RAM 64 GB, 저장공간 400 GB 이상)과 현재 개발 노트북 사양의 차이 기록
- [x] LineageOS 22.2의 nx_tab → nx 공통 기기 트리 → kernel-4.9-nx 의존성 연결과 선언된 하드웨어 저장소 목록 확인 (브랜치 파일 기준; Switchroot 고정 revision은 미확인)
- [ ] Switchroot Android 14/15의 정확한 kernel manifest·commit·defconfig 확인
- [ ] Mariko(modin) device tree 및 overlay 파일 목록 작성
- [ ] GPU·Wi-Fi·Bluetooth·오디오 커널 모듈과 firmware 파일의 실제 소스 경로 매핑
- [ ] Shield Experience blobs의 출처·버전·라이선스 및 재배포 조건 검토
- [ ] 기존 Android 포팅 소스와 라이선스 검토
- [ ] 커널·DTB·vendor 구성요소의 호환성 조사
- [ ] 실제 기기 변경 없이 빌드 환경 및 소스 구조 준비

## 4단계 — 휴대폰 보조 제어기 (호스트 전용)
- [x] 휴대폰-조이콘-PC 구조와 안전 경계 문서화
- [x] 휴대폰-PC 상태 JSON 프로토콜 초안 작성 (이전 방식; 오프라인 로컬 기록으로 전환)
- [x] Android 앱에서 입력 장치 목록 및 조이콘 버튼 이벤트 표시 (Java 소스 작성; 컴파일·실기기 검증은 미완료)
- [x] PC 주소 입력 및 네트워크 전송 기능을 제거하고 휴대폰 내부 저장소에 상태 기록/조회하는 오프라인 기능 추가 (소스 반영; 새 APK 빌드·실기기 검증 대기)
- [x] PC 호스트 전용 HTTP 상태 수신기 추가 (읽기 전용, 시뮬레이션 전용)
- [x] PC 수신기가 선택적 경로 비교 dry-run 요약을 휴대폰에 반환하도록 연결 (APK/실기기 통신 테스트 미실행)
- [x] PC 수신기 loopback 단위 테스트 3개 추가 및 GitHub Actions 실행 성공 (Run #11)
- [ ] 실제 휴대폰에서 조이콘 호환성 확인 (콘솔 연결 없이; 사용 가능할 때 진행)
- [x] Android debug APK용 GitHub Actions 빌드 및 artifact 업로드 성공 (Run #15; `SWITCH-ZERO-Mobile-debug`; 휴대폰 설치·실행 검증은 미완료)

## 5단계 — SD 카드 오프라인 패키지
- [x] SD 카드 보관용 폴더 구조와 한국어 안내서 추가
- [x] 패키지 manifest에 대상 기기·실행 제한·폴더 용도 기록
- [ ] 실제 SD 카드에 복사한 뒤 파일 열림 및 체크섬 확인 (사용자 SD 카드 접근 가능 시)
- [ ] Switch에서 실행 가능한 SD 전용 경로가 공개적으로 검증되는지 재평가

## 5단계 — SD 카드 오프라인 패키지
- [x] SD 카드 보관용 폴더 구조와 한국어 안내서 추가
- [x] 패키지 manifest에 대상 기기·실행 제한·폴더 용도 기록
- [x] GitHub Actions에서 Android APK와 문서·호스트 도구를 묶는 SD 카드 ZIP artifact 생성 작업 추가 (실행 결과 미확인)
- [ ] SD 카드 ZIP 워크플로 실행 성공 및 artifact 확인
- [ ] 실제 SD 카드에 복사한 뒤 파일 열림 및 체크섬 확인 (사용자 SD 카드 접근 가능 시)
- [ ] Switch에서 실행 가능한 SD 전용 경로가 공개적으로 검증되는지 재평가

## 진행 원칙
- Android 포팅과 부팅 진입 연구는 별도 트랙으로 관리합니다.
- 공개 자료 조사 완료를 실제 구현 또는 부팅 성공으로 표시하지 않습니다.
- 재현 가능한 근거가 없는 취약점이나 우회 방법을 가정하지 않습니다.
- 부팅 경로가 확인되기 전에는 SD 카드 파티션 변경 및 실기기 설치를 보류합니다.
- SD 카드 패키지는 보관·이동용이며 순정 Switch에서 실행되는 파일로 표시하지 않습니다.
- 휴대폰 보조 앱은 조이콘 입력 및 가상 상태 전송만 수행하며 Switch 보안·부팅 영역에 접근하지 않습니다.

## 완료 기준
각 단계는 근거 자료와 재현 가능한 결과가 있을 때만 완료 처리합니다. 조사만 한 항목을 구현 또는 부팅 성공으로 표시하지 않습니다.

- [x] 가상 부팅·합성 앱 신원·artifact SHA-256을 결합한 호스트 전용 Android 설치 dry-run 게이트 추가 (통합 테스트 4개 작성; 실행은 미확인)
