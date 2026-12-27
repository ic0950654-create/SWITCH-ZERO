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

## 7. 현재 LineageOS 공식 nx_tab V2 문서와 빌드 요구사항

2026-12-27 확인 기준, LineageOS Wiki에는 Nintendo Switch v2 [Tablet]의 별도 `variant2` 문서가 존재한다.

- 기기 코드명: `nx_tab`
- V2 SKU: `modin`
- 현재 버전: LineageOS 22.2 (Android 15)
- 이전 버전: LineageOS 21 (Android 14), 22.1
- 커널 계열: 4.9
- SoC: NVIDIA Tegra X1+ (T210B01)
- 공식 빌드 가이드의 브랜치: `lineage-22.2`
- 빌드 타깃: `nx_tab`

공식 빌드 가이드는 LineageOS 21 이상에서 RAM 64 GB 이상과 저장공간 400 GB 이상을 권장 요구사항으로 기재한다. 이는 일반적인 Android 앱 개발 요구사항이 아니라 전체 LineageOS OS 소스를 동기화하고 빌드하는 요구사항이다.

사용자가 이전에 제공한 개발용 Samsung Notebook 9 사양(Windows 10 64-bit, RAM 4 GB, 내부 C: 여유 약 24.7 GB)은 이 전체 OS 빌드 요구사항에 크게 못 미친다. 따라서 해당 노트북에서 전체 Android 15 빌드를 시도하는 것은 현실적인 경로가 아니다. SD 카드의 여유 공간만으로 RAM 부족을 해결할 수 없고, 외장 이동식 exFAT 카드에서 전체 소스 빌드를 하는 것도 권장하지 않는다. 현재 노트북은 문서 조사, 작은 호스트 도구, 파일 검증 용도로 한정하는 것이 적절하다.

### V2 부팅 전제조건의 공식 문서 확인

LineageOS의 V2 설치 문서는 다음 사항을 명시한다.

- HAC-001(-01) 등 비취약 V2는 RCM jig/Fusee 방식의 Configuration 1이 대상이 아니다.
- V2 설치를 위한 Configuration 2는 하드웨어 개조(일반적으로 modchip)된 Switch를 요구하며, Hekate는 modchip에 의해 로드되어야 한다.
- LineageOS 기기 정보 페이지도 공식 부트로더 잠금 해제 방법이 없고, 설치에는 잠금 해제된 부트로더가 필요하다고 경고한다.

따라서 현재 사용자의 순정 V2·모드칩 없음 조건에서는, Android 15의 V2 지원과 별개로 공식 문서가 제시하는 부팅 진입 조건을 충족하지 못한다. 이 점은 SD 카드 파일 구성이나 커널 소스 분석만으로 해결되지 않는다.

참고:
- V2 기기 정보: https://lineageos.github.io/lineage_wiki/devices/nx_tab/variant2/
- V2 빌드 가이드: https://lineageos.github.io/lineage_wiki/devices/nx_tab/build/variant2/
- V2 설치 전제조건: https://lineageos.github.io/lineage_wiki/devices/nx_tab/install/variant2/
- Switchroot Android 14/15 지원 개요: https://wiki.switchroot.org/wiki/android/android-14-15

이 내용은 공식 지원·빌드 문서의 정리이며, 설치를 수행하거나 보안 제한을 우회하라는 안내가 아니다.

## 8. LineageOS 22.2 기기 트리 의존성 추적 (2026-12-27)

공식 LineageOS GitHub의 `lineage-22.2` 브랜치 파일을 직접 읽어 `nx_tab` 기기 트리의 의존성 연결을 확인했다. 아래 SHA 값은 **파일 blob SHA**이며, 저장소 커밋 SHA가 아니다.

### 확인된 연결

1. `LineageOS/android_device_nintendo_nx_tab`
   - `BoardConfig.mk`는 `device/nintendo/nx/BoardConfig.mk`를 include한다.
   - 파일 blob SHA: `cf522f81d47ba7e8b27ef71df62711de683ff631`
   - `lineage.dependencies`는 `android_device_nintendo_nx`를 `device/nintendo/nx`에 배치한다.
   - 파일 blob SHA: `8dcedd0bfc07e2b2797583b33e07285db82b3936`
   - `device.mk` 역시 공통 `device/nintendo/nx/device.mk`를 상속한다.
   - 파일 blob SHA: `c180968a084ba6299f69de68e9ddfea5e02eac25`

2. `LineageOS/android_device_nintendo_nx`
   - 공통 `BoardConfig.mk`는 `TARGET_OTA_ASSERT_DEVICE := nx,nx_tab`로 두 제품 코드를 허용한다.
   - 커널 소스 경로는 `kernel/nvidia/kernel-$(TARGET_KERNEL_VERSION)-nx`로 지정된다.
   - 커널 설정은 `tegra_android_defconfig`로 지정된다.
   - `device.mk`는 `TARGET_KERNEL_VERSION ?= 4.9`를 설정한다.
   - 따라서 최종 소스 경로는 `kernel/nvidia/kernel-4.9-nx`로 해석된다.
   - 공통 트리의 `lineage.dependencies`는 다음 저장소들을 선언한다: `android_device_nvidia_t210-common`, `android_hardware_nintendo_arm-trusted-firmware`, `android_hardware_nintendo_joycond`, `android_kernel_nvidia_cypress-fmac-upstream`, `android_kernel_nvidia_exfat`, `android_kernel_nvidia_kernel-nx`, `android_kernel_nvidia_nvidia-nx`, `android_kernel_nvidia_nvgpu`, `android_kernel_nvidia_wireguard`, 여러 NVIDIA 하드웨어 저장소 및 GCC 9.3 도구체인.
   - 공통 `BoardConfig.mk` 파일 blob SHA: `8f46a62d95054439a58651d4dd8bb19de9cd242c`
   - 공통 `device.mk` 파일 blob SHA: `bea5ad0660a793b7d5f469fa152bb615bbaff69b`
   - 공통 `lineage.dependencies` 파일 blob SHA: `7b68abc77cc97fae7fdabe530772b8fefd89d693`

3. `LineageOS/android_kernel_nvidia_kernel-nx`
   - `lineage-22.2` 브랜치의 Makefile은 Linux `4.9.141`을 표시한다.
   - 파일 blob SHA: `c57bbb38c5542ed75c05d6007ae004d2b19d1cda`
   - 이 버전 문자열은 소스 Makefile에서 직접 확인한 값이다. 개별 기기 빌드 산출물의 커널 해시 또는 manifest의 고정 커밋 SHA와 동일한 뜻은 아니다.

### 아직 확인되지 않은 부분

- Switchroot의 별도 Android 14/15 manifest XML에서 각 저장소를 어떤 revision으로 고정하는지 확인하지 못했다.
- 위에서 확인한 LineageOS 22.2 의존성은 브랜치 파일 기준이며, Switchroot 배포 빌드가 동일한 각 저장소 커밋을 사용했는지까지 입증하지는 않는다.
- `modin`별 DTB/DT overlay 선택과 실제 패키지 내 파일 매핑은 별도 검증이 필요하다.
- 커널 defconfig의 실제 경로와 빌드 산출물 해시 연결은 추가 확인이 필요하다.

참고 저장소:
- https://github.com/LineageOS/android_device_nintendo_nx_tab/tree/lineage-22.2
- https://github.com/LineageOS/android_device_nintendo_nx/tree/lineage-22.2
- https://github.com/LineageOS/android_kernel_nvidia_kernel-nx/tree/lineage-22.2
- https://github.com/LineageOS/android_device_nvidia_t210-common/tree/lineage-22.2

이번 단계는 공개 소스의 읽기 전용 분석이다. 빌드·설치·부팅 또는 보안 제한 변경은 수행하지 않았다.
