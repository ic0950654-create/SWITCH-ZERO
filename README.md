# SWITCH-ZERO

Nintendo Switch V2(HAC-001(-01), Mariko)에서 안드로이드를 구동할 수 있는지 연구하는 프로젝트입니다.

## 목표
- 기기 및 부팅 구조에 관한 공개 자료 조사
- Switchroot Android 등 기존 안드로이드 포팅 기술과 하드웨어 지원 범위 정리
- 모드칩·메인보드 개조 없이 가능한 경로가 공개적으로 검증되어 있는지 확인
- 실험 결과와 추측을 분리해 기록
- SD 카드에 프로젝트 자료를 보관할 수 있는 오프라인 패키지 구조 제공

## 현재 확인된 조건
- 기종: Nintendo Switch V2 배터리 개선판 (사용자 확인)
- 시스템 버전: 23.6.0 (사용자 확인)
- 상태: 순정 (사용자 확인)
- 모드칩: 없음 (사용자 확인)
- 목표: SD 카드만 이용해 실행하는 방법 탐색

## 중요한 기술적 한계
Mariko 기반 V2는 초기 Erista V1과 부팅 보안 및 RCM 취약점 상태가 다릅니다. SD 카드에 안드로이드 파일을 저장하는 것만으로는 부팅할 수 없습니다. 현재 공개적으로 검증된 일반적인 V2 안드로이드 설치 경로에는 별도의 부팅 진입 수단이 필요합니다.

이 저장소의 SD 카드 패키지는 문서·진단 도구·Android 보조 앱을 보관하기 위한 것입니다. **순정 Switch에서 실행되는 홈브류나 부팅 파일이 아니며, SD 카드에 복사해도 Switch에서 실행되지 않습니다.** Android APK는 Android 휴대폰용이고, 호스트 진단 도구는 호환되는 PC용입니다.

이 저장소는 검증되지 않은 취약점이나 부팅 방법이 존재한다고 가정하지 않습니다. 보안 우회용 익스플로잇 코드, 무단 접근 또는 보호 기능 무력화 절차를 배포하지 않고, 공개 자료 분석과 안전한 호환성 연구에 집중합니다.

## 문서
- [SD 카드 패키지 안내](SD_CARD/README_SD_KO.md)
- [휴대폰 보조 제어기 설계](MOBILE/README.md)
- [휴대폰-PC 상태 프로토콜](MOBILE/PROTOCOL.md)
- [펌웨어 메타데이터 비교 도구](TOOLS/firmware-compare/README.md)
- [구형 코드 단계별 재사용 계획](RESEARCH/LEGACY_PORTING_PLAN.md)
- [로컬 HTTP 진단기](TOOLS/legacy-diagnostic/README.md)
- [개발 로드맵](ROADMAP.md)
- [부팅 보안 조사](RESEARCH/BOOT_SECURITY.md)
- [Mariko 하드웨어 분석](RESEARCH/MARIKO_ANALYSIS.md)
- [펌웨어 23.6.0 기록](RESEARCH/FIRMWARE_23.6.0.md)
- [Android 커널 및 포팅 조사](ANDROID/PORTING.md)
- [Android 커널·드라이버 호환성 매트릭스](ANDROID/COMPATIBILITY_MATRIX.md)

## 상태
조사 및 호스트 전용 도구 개발 단계. 실제 기기 부팅 성공이나 무모드칩 부팅 가능성은 아직 확인되지 않았습니다.
