# SWITCH-ZERO SD Card Pack (보관·오프라인 자료용)

## 목적
이 폴더는 SWITCH-ZERO 조사 자료와 검증 가능한 파일을 SD 카드에 보관하기 위한 패키지 구조입니다.

**중요한 제한:** 이 패키지는 Nintendo Switch V2/Mariko의 순정 부팅 경로가 아닙니다. SD 카드에 복사해도 Switch에서 프로그램이 자동 실행되거나 Android가 부팅되지 않습니다. 현재 순정 V2, HOS 23.6.0, 모드칩 없음 조건에서 SD 카드만으로 임의 코드를 실행하는 공개 검증 경로는 확인되지 않았습니다.

## SD 카드에 복사할 구조
SD 카드 루트에 `SWITCH-ZERO` 폴더를 만들고 다음 항목을 보관합니다.

```text
SD카드/
└── SWITCH-ZERO/
    ├── README_SD_KO.md
    ├── manifest.json
    ├── DOCUMENTS/
    │   └── (프로젝트 문서와 조사 기록)
    ├── ANDROID_COMPANION/
    │   └── (Android 보조 앱 APK — Switch용 실행 파일이 아님)
    ├── HOST_TOOLS/
    │   └── (PC에서 실행하는 호스트 전용 진단 도구)
    └── RESULTS/
        └── (테스트 결과와 체크섬 기록)
```

## 파일 구분
- `ANDROID_COMPANION`: Android 휴대폰용 보조 앱입니다. Switch에서 실행할 수 없습니다.
- `HOST_TOOLS`: Python 등 PC 환경에서 실행하는 호스트 전용 도구입니다. Switch에서 실행할 수 없습니다.
- `DOCUMENTS`: 조사 문서, 제한 사항, 사용 설명서입니다.
- `RESULTS`: 테스트 로그와 SHA-256 체크섬 기록입니다.

## 안전한 사용 순서
1. 기존 SD 카드 자료를 덮어쓰지 않도록 먼저 백업합니다.
2. SD 카드에 `SWITCH-ZERO` 폴더를 만듭니다.
3. 프로젝트에서 필요한 문서와 파일을 해당 하위 폴더에 복사합니다.
4. 파일을 복사한 뒤 PC 또는 휴대폰에서 파일이 열리는지 확인합니다.
5. Switch의 기존 파티션이나 부팅 파일은 수정하지 않습니다.

## 현재 실행 가능 범위
- SD 카드: 프로젝트 파일 보관·이동 가능
- Android APK: Android 휴대폰용이며 Switch에서 실행 불가
- HOST_TOOLS: 지원되는 PC Python 환경용이며 Switch에서 실행 불가
- 순정 Switch V2: 이 패키지 자체로는 실행 불가

부팅 진입 경로가 공개 자료로 검증되기 전에는 Switch용 부팅 파일, 파티션 변경 또는 실기기 설치를 시도하지 않습니다.


## 자동 ZIP 패키지 만들기
GitHub 저장소의 Actions에서 `Host-only Python tests` 워크플로를 실행하면 Android debug APK 빌드 뒤 SD 카드 ZIP을 조립합니다.
- Actions 실행 결과의 Artifacts에서 `SWITCH-ZERO-SD-CARD`를 다운로드합니다.
- ZIP을 풀면 내부에 `SWITCH-ZERO` 폴더가 있습니다.
- 이 ZIP은 문서, 호스트용 진단 도구, Android 휴대폰용 APK를 묶은 보관 패키지입니다.
- APK는 Switch에서 실행되지 않으며, 이 ZIP도 순정 Switch V2의 부팅 경로를 제공하지 않습니다.
- 워크플로가 아직 실행 중이거나 실패했다면 Artifact가 표시되지 않을 수 있습니다.
