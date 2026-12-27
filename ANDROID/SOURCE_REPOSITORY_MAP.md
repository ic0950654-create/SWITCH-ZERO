# Switchroot 소스 저장소 추적표

**조사 기준:** 2026-12-27  
**대상:** SWITCH-ZERO / Nintendo Switch V2 (Mariko, `modin`)  
**목적:** Switchroot 공식 개발자 문서가 지목한 공개 소스 저장소와 현재 확인 가능한 범위를 기록한다.

> 주의: 저장소 경로를 확인한 것과 특정 Android 14/15 빌드가 그 저장소의 특정 커밋을 사용했다고 입증하는 것은 다르다. 아래 표는 재현 가능한 manifest pinning이 끝나기 전의 소스 지도이며, 빌드 구성표가 아니다.

## 1. 공식 개발자 문서가 직접 연결한 저장소

Switchroot Bootstack Documentation은 배포 파일과 소스 저장소를 다음과 같이 연결한다.

| 구성요소 | 공개 저장소 | 확인된 역할 | 남은 검증 |
|---|---|---|---|
| Linux kernel | https://gitlab.com/switchroot/kernel/l4t-soc-tegra | Switchroot L4T SoC 커널 트리 | Android 14/15 manifest가 고정한 branch와 commit |
| NVIDIA kernel base/fork | https://github.com/CTCaer/switch-l4t-kernel-nvidia | Tegra/NVIDIA 커널 기반의 공개 fork | 현재 Android 빌드에서 직접 쓰는지 여부 및 정확한 revision |
| NVIDIA GPU kernel driver | https://gitlab.com/switchroot/kernel/l4t-kernel-nvgpu | nvgpu 관련 커널 구성요소 | kernel tree와의 revision/ABI 일치 |
| Device-tree common | https://gitlab.com/switchroot/kernel/l4t-platform-tegra-common | Tegra 플랫폼 공통 DT 구성 | Mariko에 적용되는 파일과 overlay |
| Device-tree T210 common | https://gitlab.com/switchroot/kernel/l4t-platform-t210-common | Tegra T210 공통 DT 구성 | T210B01/Mariko 구체 노드 |
| Device-tree T210 SoC | https://gitlab.com/switchroot/kernel/l4t-soc-t210 | T210 SoC 레벨 DT 구성 | 사용 branch, overlay 및 빌드 산출물 관계 |
| NX platform DT fork | https://github.com/CTCaer/switch-l4t-platform-t210-nx | Switch용 T210 플랫폼 DT 관련 소스 | Switchroot Android 14/15에서의 정확한 사용 여부 |
| Android device tree | https://gitlab.com/switchroot/android/android_device_nintendo_nx | Switch 공통 Android 기기 설정 | Android 14/15 branch/commit 및 manifest pin |
| Android firmware bundle | https://gitlab.com/switchroot/android/nx-firmware | NX Android용 무선 펌웨어/설정 및 boot firmware 자료 | 각 binary의 정확한 대상 SKU·버전·재배포 조건 |

출처: Switchroot Bootstack Documentation  
https://gitlab.com/switchroot/bootstack/documentation

## 2. Android device tree에서 확인된 역사적 근거

공개된 `android_device_nintendo_nx`의 `lineage-19.1` 브랜치 검색 결과는 이 트리가 `odin`, `modin`, `vali`, `fric` 변형을 한 트리에서 다루도록 설계되었음을 설명한다. 같은 기록은 U-Boot가 `ro.hardware.sku`를 설정한다고 기술한다.

다만 해당 기록은 2023년의 LineageOS 19.1 시점 자료다. 이 기록만으로 Android 14/15의 현재 DTB 구성, Mariko overlay 또는 부팅 지원 경로를 단정하지 않는다.

확인된 참고:
- 저장소: https://gitlab.com/switchroot/android/android_device_nintendo_nx/-/tree/lineage-19.1
- 기록된 커밋: `6f93643b` (2023-10-10)
- Android 14/15 최신 pinning 근거: 미확인

## 3. Wi-Fi / Bluetooth 펌웨어 출처 단서

`nx-firmware` 저장소 README는 다음 파일의 출처 범주를 설명한다.

| 파일 | README에 기록된 설명 | 상태 |
|---|---|---|
| `CYW4356A3_001.004.009.0092.0095.bin` | Nintendo Switch HOS stock dump의 Bluetooth patchfile | 파일 존재/설명 확인; Mariko V2 개별 검증 미완료 |
| `brcmfmac4356A3-pcie.txt` | Nintendo Switch HOS stock dump의 Wi-Fi NVRAM (ccode 수정 포함) | 파일 존재/설명 확인; 실제 모듈 매칭 미완료 |
| `brcmfmac4356-pcie.clm_blob` | mdarcy Android stock dump의 CLM data | Switch V2 원본이라고 볼 근거 없음 |
| `bl33.bin` | 커스텀 빌드, switch-l4t-uboot의 `v10_03_2024`를 출처로 기재 | 부트 펌웨어 바이너리; 사용 조건과 빌드 재현성 별도 확인 필요 |

저장소: https://gitlab.com/switchroot/android/nx-firmware  
README에 표시된 최신 커밋: `521295de` (2024-12-31)

주의: 펌웨어 파일의 이름이나 저장소에 존재한다는 사실만으로 V2 기기에서 사용 가능하다고 판단하지 않는다. 바이너리별 라이선스·재배포 허용 여부도 확인 전에는 복제/배포하지 않는다.

## 4. 커널 버전과 커밋을 해석할 때의 주의점

Switchroot Android 14/15 Wiki는 Android 14를 LineageOS 21, Android 15를 LineageOS 22.2로 설명하고, 커널을 Switchroot downstream L4T kernel로 표기한다. 기반 계열로 rel-shield-r kernel-4.9 및 r35 kernel-nvidia, GPU 구성요소로 kernel-nvgpu를 언급한다.

이 설명은 상위 수준의 계보 정보다. 저장소의 오래된 태그나 과거 Android 브랜치 커밋을 Android 14/15의 정확한 revision으로 간주하면 안 된다. 특히 검색에서 확인되는 과거 `l4t-kernel-4.9` 태그(`linux-5.1.0_r2` 등)는 Android 14/15의 pin을 입증하지 않는다.

## 5. 남은 조사 항목

- [ ] Android 14/15의 실제 repo manifest와 모든 project revision 수집
- [ ] kernel, nvgpu, DT 저장소의 manifest 고정 SHA를 교차 검증
- [ ] `modin` DTB/overlay 파일명, include 관계, 빌드 산출물 매핑
- [ ] Wi-Fi/BT 드라이버 모듈과 펌웨어 파일의 실제 연결 관계 확인
- [ ] GPU userspace blobs의 출처·버전·라이선스 확인
- [ ] Android 11과 Android 14/15 간 Mariko 관련 변경 이력 비교


## 5. Android 14/15 manifest pinning 상태 재점검

2026-12-27에 Switchroot의 공개 `android/manifest` 프로젝트를 다시 확인했다. 프로젝트 자체는 존재하지만, 이번 공개 웹 조회에서는 저장소 트리와 Android 14/15용 `default.xml` 또는 include manifest의 내용을 읽을 수 없었다. 따라서 현재 시점의 manifest branch, project revision, kernel/DT 저장소의 고정 SHA를 확보했다고 기록하지 않는다.

- Manifest 프로젝트: https://gitlab.com/switchroot/android/manifest (Project ID 13548912)
- 확인 결과: 프로젝트 존재 확인; manifest XML 및 revision 목록 미확인
- Android device tree의 2023년 LineageOS 19.1 커밋 `6f93643b`는 과거의 SKU 구조 설명에만 사용한다. 당시 커밋 설명은 패키지 DTB가 `odin`만 포함하고 다른 변형은 후속 작업 대상으로 적고 있으므로, 이를 Android 14/15의 DTB 구성으로 오해하면 안 된다.

추가적인 교차 확인 단서로, 2026-02-01 날짜의 LineageOS 22.2 `nx_tab` 버그 보고에는 커널 release string `4.9.141-g4d926f3d570e`가 기재되어 있다. 이는 실제 배포 빌드에서 관찰된 커널 버전 문자열의 단서일 뿐, Switchroot 소스 저장소의 commit SHA나 Mariko V2 SKU별 커널 선택을 입증하지 않는다.

### 조사 상태 정정

- [x] Switchroot Android manifest 프로젝트의 존재 확인
- [ ] Android 14/15 manifest XML 및 include manifest 확보
- [ ] manifest에 고정된 각 저장소의 정확한 revision SHA 확보
- [ ] nx_tab 배포 커널 release string과 실제 커널 저장소 commit 간 연결 확인

## 6. 현재 결론

공식 문서에서 커널·DT·펌웨어의 소스 저장소 경로와 manifest 프로젝트의 존재까지는 식별했다. 그러나 Android 14/15의 정확한 pinned commit, V2 전용 DT overlay, 개별 드라이버-펌웨어 매핑은 아직 확인되지 않았다.

이 문서는 공개 소스의 구조를 조사하는 문서이며, 순정·무모드칩 Switch V2에서 SD 카드만으로 Android를 시작할 수 있는 경로를 입증하지 않는다. 보안 우회, 부트 체인 변경, 파티션 변경 또는 실기기 설치 절차는 다루지 않는다.

공식 문서에서 커널·DT·펌웨어의 소스 저장소 경로까지는 식별했다. 그러나 Android 14/15의 정확한 pinned commit, V2 전용 DT overlay, 개별 드라이버-펌웨어 매핑은 아직 확인되지 않았다.

이 문서는 공개 소스의 구조를 조사하는 문서이며, 순정·무모드칩 Switch V2에서 SD 카드만으로 Android를 시작할 수 있는 경로를 입증하지 않는다. 보안 우회, 부트 체인 변경, 파티션 변경 또는 실기기 설치 절차는 다루지 않는다.
