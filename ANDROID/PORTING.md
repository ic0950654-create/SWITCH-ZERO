# Android 포팅 조사

## 기존 기반
Switchroot는 Nintendo Switch용 Android 및 Linux 포팅을 개발하는 공개 프로젝트입니다.

## Mariko 지원 범위
- Switchroot Android 14/15 문서는 odin(V1), modin(V2), vali(Lite), fric(OLED) 등 모든 SKU 지원을 설명합니다.
- Switchroot FAQ는 Mariko(V2), Lite, OLED에서 Android/Linux 실행이 가능하지만 모드칩이 필요하다고 명시합니다.
- 따라서 'Mariko용 Android 포팅이 존재한다'는 사실은 '순정 Mariko에서 모드칩 없이 부팅할 수 있다'는 뜻이 아닙니다.

## Android 버전별 참고
- Android 14/15: Switchroot의 최신 안내에서 여러 Switch SKU 지원을 명시합니다.
- Android 11: Switchroot 안내에 Mariko V2/Lite/OLED 지원이 명시되어 있습니다.
- Android 10: Switchroot의 Android 10 안내는 기본적으로 RCM 취약 V1 또는 하드웨어 개조된 패치 V1을 요구하며, 일반 순정 Mariko V2 지원 경로로 안내하지 않습니다.
- 실제 설치·부팅 전제조건은 사용하려는 Android 릴리스와 부트로더 버전에 따라 달라질 수 있습니다.

## 구성요소 조사
세부 항목별 공개 근거, 확인 수준 및 미확인 사항은 [Android 커널·드라이버 호환성 매트릭스](COMPATIBILITY_MATRIX.md)에 정리했습니다.

현재 조사 범위:
- Linux 커널 및 기기별 패치
- device tree / DTB
- Android boot image 및 vendor 구성
- GPU, 디스플레이, 터치, 오디오, Wi-Fi, Bluetooth
- Joy-Con 및 도킹 지원
- USB-C, 전원·열·배터리
- SD 카드 파티션 및 파일시스템 요구사항

## 현재 결론
Android 포팅 기술은 기존 Switchroot 프로젝트를 기반으로 조사할 수 있습니다. 그러나 이 프로젝트의 가장 큰 미해결 문제는 Android 이미지 제작이 아니라, 순정 V2에서 모드칩 없이 사용자 지정 부트로더를 시작할 수 있는 공개 검증된 경로의 존재 여부입니다.

부팅 진입 경로가 확인되기 전에는 SD 카드 파티션 변경이나 실기기 설치를 진행하지 않습니다.

## 참고 자료
- Switchroot Android 14/15: https://wiki.switchroot.org/wiki/android/android-14-15
- Switchroot Android 11 setup: https://wiki.switchroot.org/wiki/android/android-11/11-r-setup-guide
- Switchroot FAQ: https://wiki.switchroot.org/wiki/faq
- Switchroot Android 10 setup: https://wiki.switchroot.org/wiki/android/android-10/10-q-setup-guide
- Switchroot 프로젝트: https://switchroot.org/

## 호스트 전용 설치 흐름 프로토타입
`TOOLS/virtual-secure-boot/installer_flow.py`를 통해 가상 부팅 모델과 Android 패키지 메타데이터 검사 흐름을 연결했습니다.
- 이 프로토타입은 Android 이미지 설치가 아니라 설치 전 점검 계획(dry-run)만 생성합니다.
- 가상 인증 상태가 모두 통과하고 패키지의 필수 메타데이터가 있을 때만 `dry_run_ready`를 반환합니다.
- 상태가 거부/미확인이거나 메타데이터가 불완전하면 `blocked`로 종료합니다.
- 실제 스위치의 인증을 속이거나 BootROM/Package1 검증을 통과시키는 기능은 없습니다.
- 호스트 단위 테스트 8개가 가져온 소스 스냅샷에서 통과했습니다. 실기기 및 GitHub Actions 검증은 아닙니다.

## Android 패키지 무결성 사전 검사기
`TOOLS/virtual-secure-boot/package_inspector.py`를 추가했습니다.
- 패키지 이름·버전·상대 파일 경로·기대 SHA-256을 검사합니다.
- 파일 크기와 실제 SHA-256을 계산하고 기준값과 비교합니다.
- 경로 탈출, 파일 누락, 지원하지 않는 파일 형식, 잘못된 해시 또는 불일치를 차단합니다.
- 이 검사는 무결성 비교이며 서명 검증이나 공급자 진위 확인이 아닙니다.
- 파일 실행, 압축 해제, 설치, USB/콘솔 통신은 하지 않습니다.
- 예시 파일은 테스트용 텍스트이며 실제 Android 이미지가 아닙니다.
