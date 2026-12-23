# Android 포팅 조사

## 기존 기반
Switchroot 프로젝트는 Nintendo Switch용 Android 포팅을 제공해 왔습니다. 다만 Mariko V2에서 실제 설치·부팅을 하려면 지원되는 부팅 진입 수단이 필요하며, Android 이미지 파일만 SD 카드에 복사하는 것으로는 충분하지 않습니다.

## 구성요소 조사
- Linux 커널 및 기기별 패치
- device tree / DTB
- Android boot image 및 vendor 구성
- GPU, 디스플레이, 오디오, Wi-Fi, Bluetooth 드라이버
- Joy-Con 및 도킹 지원
- SD 카드 파티션 및 파일시스템 요구사항

## 범위
기존 포팅의 호환성·라이선스·빌드 요구사항을 조사합니다. 부팅 진입 문제가 해결되었다고 가정하지 않으며, 실제 기기에서 확인되지 않은 기능은 지원 완료로 표시하지 않습니다.
