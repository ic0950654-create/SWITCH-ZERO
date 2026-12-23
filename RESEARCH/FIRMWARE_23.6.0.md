# 시스템 버전 23.6.0 조사 기록

## 대상 기기
- 기종: Nintendo Switch V2 / Mariko (사용자 확인)
- 시스템 버전: 23.6.0 (사용자 확인)
- 상태: 순정 (사용자 확인)
- 모드칩: 없음 (사용자 확인)

## 닌텐도 공식 업데이트 설명
- 배포일: 2026년 12월 10일 (한국 지원 페이지 기준)
- 공식 설명: 몇 가지 문제 수정 및 동작 안정성 향상
- 공식 공지에는 구체적인 보안 취약점 수정 목록이나 부팅 체인 변경 내용이 공개되어 있지 않습니다.

## 공개 시스템 변경 기록
SwitchBrew의 23.6.0 분석 페이지는 다음 시스템 구성요소가 업데이트되었다고 기록합니다.
- 시스템 모듈: ssl, erpt
- 시스템 데이터: ErrorMessage, BrowserDll, FirmwareDebugSettings, BootImagePackage 계열 등
- 브라우저 관련 리소스도 일부 변경된 것으로 기록되어 있습니다.
- 해당 페이지는 보안 결함 수정 목록을 아직 확정하지 않았습니다.

## 연구상 해석
1. 공식 릴리스 노트만으로는 23.6.0에서 부팅 보안이 변경되었는지 판단할 수 없습니다.
2. 시스템 파일이 업데이트되었다는 사실만으로 부팅 취약점 수정 또는 새로운 취약점 존재를 결론 내릴 수 없습니다.
3. Mariko의 기존 RCM 취약점 비적용은 펌웨어 숫자만의 문제가 아니라 하드웨어 세대 및 BootROM 차이와 관련됩니다.
4. 공개된 Mariko 연구 중 HOS 23.0.1을 기준으로 한 조사에서는 재현 가능한 소프트웨어 전용 네이티브 코드 실행 경로가 입증되지 않았습니다. 이 결과를 23.6.0에 대한 직접 검증 결과로 취급하지 않습니다.

## 현재 결론
- 23.6.0의 공식 변경 설명: 확인 완료
- 업데이트된 시스템 구성요소 목록: 공개 분석 자료에서 확인
- 부팅 보안 관련 구체적 수정 여부: 미확인
- 23.6.0 순정 Mariko에서 무모드칩 부팅 가능 여부: 미확인 / 재현 사례 확인 안 됨
- 이 펌웨어에서 Android 부팅 성공: 확인되지 않음

## 다음 조사
- 23.5.0 및 23.6.0 사이의 공개 메타데이터 차이 확인
- BootImagePackage 관련 변경이 실제로 어떤 의미인지 신뢰할 수 있는 자료로 검토
- 공개 Mariko 연구에서 23.6.0을 직접 다룬 재현 결과가 나오는지 추적
- 공식 공지와 분석자의 추정을 구분해 기록

## 참고 자료
- Nintendo Korea — 본체 업데이트: https://support.nintendo.com/kr/switch/system_update/index.html
- Nintendo UK — System Update Information: https://www.nintendo.com/en-gb/Support/Troubleshooting/Nintendo-Switch-System-Update-Information-1445507.html
- SwitchBrew — 23.6.0 change log: https://switchbrew.org/wiki/23.6.0
- Mariko 공개 연구 이슈 (기준 HOS 20.x–23.0.1): https://github.com/KriskoAdam/project-zero-switch-mariko/issues/5
