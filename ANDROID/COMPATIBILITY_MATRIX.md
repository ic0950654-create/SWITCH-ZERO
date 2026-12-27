# Android 커널·드라이버 호환성 매트릭스

**조사 기준:** 2026-12-27  
**대상:** Nintendo Switch V2 / Mariko (HAC-001(-01), T210B01 계열)  
**증거 범위:** Switchroot 공개 문서. 이 문서는 소스 트리의 모든 파일을 역추적한 결과나 실기기 시험 결과가 아니다.

## 1. 먼저 구분해야 할 호환성

| 구분 | 확인된 범위 | 프로젝트에 미치는 의미 |
|---|---|---|
| Android 10 | Switchroot 안내는 Switch V1 계열을 대상으로 함 | 순정 Mariko V2의 목표 이미지로 사용할 근거가 없음 |
| Android 11 | Switchroot 안내에 Mariko V2/Lite/OLED 지원이 명시됨 | Mariko용 포팅 기반은 존재하지만 모드칩이 필요함 |
| Android 14/15 | `odin`(V1), `modin`(V2), `vali`(Lite), `fric`(OLED) SKU 지원 | 현재 공개된 최신 포팅 기반. 역시 순정·무모드칩 부팅을 뜻하지 않음 |

이 프로젝트의 기기는 사용자가 보고한 조건상 순정 V2이며 모드칩이 없다. 따라서 위의 Mariko용 Android 이미지 지원 사실만으로 현재 기기에서 부팅할 수 있다고 판단하면 안 된다. 공개 Switchroot FAQ는 Mariko 기기에서 Android/Linux를 실행할 수 있지만 모드칩이 필요하다고 안내한다.

## 2. 커널 및 하드웨어 구성요소 매트릭스

| 영역 | Switchroot 공개 자료에서 확인된 사항 | V2 포팅에서 확인해야 할 것 | 현재 증거 상태 |
|---|---|---|---|
| SoC / CPU | Mariko는 V2 계열의 SoC SKU(`modin`)로 구분됨 | SoC별 보드 설정, CPU topology, 전원·클럭 테이블 | 공개 SKU 지원 확인; 세부 설정 파일 매핑 미완료 |
| Linux 커널 | Android 14/15는 Switchroot downstream L4T 커널을 사용하며 rel-shield-r kernel-4.9 및 r35 kernel-nvidia 계열을 기반으로 한다고 문서화 | 정확한 커밋, Switchroot 패치셋, 빌드 설정, Mariko별 변경점 | 계열 확인; 정확한 커밋·패치 목록 미확인 |
| 부트 이미지 / 로더 | Android 릴리스는 Switch 전용 부팅 구성과 Switchroot 로더를 사용 | boot image 헤더/페이지 크기, ramdisk 구성, 부트 인자, 로더와 커널 인터페이스 | 개념 확인; 바이너리별 검증 미실시 |
| Device Tree / DTB | 기기별 Android 설치 자료에서 `nx-plat.dtimg` 등 Switch 플랫폼 DT 이미지가 사용됨 | V2 SKU가 선택하는 DTB/overlay, 패널·메모리·전원 노드 차이 | 파일 종류 확인; V2별 노드 비교 미실시 |
| GPU | Android 14/15 문서는 `kernel-nvgpu`를 명시하고 Shield Experience 9.2.x blobs를 사용한다고 설명 | 커널 GPU 드라이버와 userspace blob 버전의 일치, EGL/Vulkan/OpenGL 경로 | 구성 계열 확인; blob 출처·라이선스·정확한 버전 매핑 미완료 |
| 디스플레이 | Switchroot Android는 태블릿/TV 빌드를 제공하고 도킹 시 composition/overlay 지원을 안내 | 내장 패널 초기화, 해상도·회전, HDMI/DP 출력, hotplug 및 suspend 복귀 | 기능 수준 공개 문서 확인; V2 실측 미실시 |
| 터치 | Switchroot는 태블릿 빌드와 터치 설정 항목을 제공하며 패널 튜닝 옵션을 문서화 | 터치 컨트롤러 드라이버, 패널별 tuning, 좌표 회전 및 recovery 입력 | 설정 존재 확인; 세부 드라이버·패널 매핑 미완료 |
| Wi-Fi | Android 11 자료는 Wi-Fi 지원·안정성 개선을 기록. Android 14/15 설정 문서는 Wi-Fi 대역폭 옵션과 펌웨어 문제 완화 옵션을 설명 | Mariko 보드의 Wi-Fi 칩/펌웨어, 커널 모듈, 규제 도메인, 2.4/5GHz 회귀 시험 | 기능 및 조정 옵션 확인; 칩별 파일 매핑·실측 미완료 |
| Bluetooth | Android 배포판에서 Bluetooth 및 컨트롤러 연결을 지원하며 Joy-Con 페어링 데이터 준비 절차가 문서화됨 | BT 컨트롤러/펌웨어, MAC 설정, 재부팅 후 페어링 지속성 | 기능·설정 확인; Mariko별 저수준 매핑 미완료 |
| 오디오 | Android/도킹 사용 지원은 안내되어 있으나 이번 조사에서 V2의 codec·routing 드라이버 파일까지 확인하지 못함 | 내장 스피커, 헤드폰, HDMI 오디오, 마이크/입출력 경로 | 추가 조사 필요 |
| Joy-Con / 레일 | Switch Configuration 기능, 레일 연결 지원 옵션, Bluetooth 페어링 데이터 준비 절차가 문서화됨 | 레일 연결/분리 이벤트, 버튼·스틱·자이로, sleep/wake 및 재연결 | 기능·설정 확인; 사용자 기기 실험 미실시 |
| USB-C / 도킹 | 도킹 및 USB 관련 설정이 공개 문서에 존재 | USB role switching, 충전, 데이터, DP Alt Mode/HDMI 경로 간 상호작용 | 기능 수준 확인; 보드별 검증 미실시 |
| 전원 / 열 / 배터리 | Switchroot 설정 문서는 CPU/GPU 클럭 및 전력 관련 설정을 안내 | Mariko 전압·클럭 테이블, thermal throttling, 팬, suspend/resume, 충전 중 안정성 | 설정 계열 확인; 안전한 장시간 시험 미실시 |
| microSD / 저장소 | Android 설치는 microSD 파티션 및 파일 배치 구조를 전제로 함 | 카드 호환성, 파일시스템, 성능, 오류 복구 및 데이터 보존 | 설치 문서 확인; 사용자의 실제 카드 검증은 미완료 |
| 카메라 / 기타 센서 | 이번에 확인한 공식 문서에서 Switch V2 Android 카메라 지원을 확인하지 못함 | 실제 하드웨어 존재 여부와 센서 드라이버 유무를 별도 확인 | 지원 여부 미확인; 필수 기능으로 가정하지 않음 |

## 3. Android 14/15의 공개 커널 기반

Switchroot Android 14/15 안내에서 확인되는 상위 수준의 기반은 다음과 같다.

- Android 14: LineageOS 21 기반
- Android 15: LineageOS 22.2 기반
- 커널: Switchroot downstream L4T kernel
- 커널 기반 계열: rel-shield-r kernel-4.9 및 r35 kernel-nvidia
- GPU 커널 구성요소: kernel-nvgpu
- 사용자 공간 blobs: Shield Experience 9.2.x

위 내용은 기반 계열에 대한 설명이다. 실제 빌드를 재현하려면 해당 릴리스의 정확한 manifest, repository revision, defconfig, device tree, proprietary blob 목록과 라이선스를 추가로 확인해야 한다.

## 4. 다음에 필요한 소스 수준 조사

아직 완료로 표시하지 않을 항목:

1. Switchroot Android 14/15의 정확한 kernel manifest와 commit SHA 기록
2. Mariko(`modin`) 대상 device tree 및 overlay 파일 목록 작성
3. GPU·Wi-Fi·Bluetooth·오디오 관련 커널 모듈과 firmware 파일을 실제 소스 경로에 매핑
4. Shield Experience blobs의 출처, 버전, 재배포 조건 및 라이선스 확인
5. Android 11과 14/15 사이의 Mariko 관련 변경점을 문서/manifest 기준으로 비교
6. 실기기 테스트가 가능한 합법적 지원 환경이 확보되기 전까지는 빌드 성공과 부팅 성공을 별도 상태로 유지

## 5. 프로젝트 판단

현재까지의 공개 근거로는 **Mariko용 Android 포팅 자체는 존재**하지만, **순정·무모드칩 V2에서 SD 카드만으로 시작할 수 있는 공개 검증 부팅 경로는 확인되지 않았다.** 따라서 커널·드라이버 분석은 포팅 기반을 이해하고 향후 지원 환경을 준비하는 연구로 계속하되, 부팅 진입 문제를 해결한 것으로 표현하지 않는다.

실기기 설치, 파티션 변경, 보안 우회는 이 문서의 범위에 포함하지 않는다.

## 참고 자료

- Switchroot Android 14/15: https://wiki.switchroot.org/wiki/android/android-14-15
- Switchroot Android 11 setup: https://wiki.switchroot.org/wiki/android/android-11/11-r-setup-guide
- Switchroot FAQ (Mariko 지원 전제조건): https://wiki.switchroot.org/wiki/faq
- Switchroot Android 10 setup: https://wiki.switchroot.org/wiki/android/android-10/10-q-setup-guide
- Switchroot 14/15 settings guide: https://wiki.switchroot.org/wiki/android/android-14-15/11-r-ini-guide
- Switchroot common issues: https://wiki.switchroot.org/wiki/common-issues
