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

## BootImagePackage에서 확인된 변경
SwitchBrew의 23.6.0 분석 페이지에 따르면 BootImagePackage의 RomFS에서 `/nx/package2`가 업데이트되었고, 커널 및 KIP 모듈이 갱신되었습니다.

### Kernel
- KSession에 named port를 통해 연결된 세션인지 추적하는 필드가 추가되었습니다.
- 해당 조건에서 KServerSession의 요청 수신 및 응답 전송 과정에 전달된 copy/move handle을 폐기합니다.
- SwitchBrew는 이 변경이 침해된 프로세스에서 sm 핸들이 유출되는 것을 차단한다고 설명합니다.

### FS
- Path/FspPath를 사용하는 명령은 첫 0x300바이트 안에 NUL 종료 문자가 있는지 확인합니다.
- fsp-srv의 SetCurrentProcess가 한 번만 호출되도록 원자적 상태 필드 및 관련 검사가 추가되었습니다.
- 관련 필드가 설정되지 않은 경우 일부 명령은 오류를 반환하도록 변경되었습니다.

### Loader 및 Process Manager (pm)
- fsp-ldr 및 fsp-pr 초기화와 관련된 코드가 변경되어 SetCurrentProcess가 서비스 객체 생성 과정에서 한 번만 호출되도록 조정되었습니다.

## 이 변경이 의미하는 것과 의미하지 않는 것
- 의미하는 것: 실행 중인 시스템의 커널 세션 핸들 처리와 파일시스템 서비스의 입력·초기화 검증이 강화되었습니다.
- 의미하지 않는 것: 이 변경 목록만으로 Mariko BootROM의 취약점이 수정되었다거나, 새로운 소프트웨어 전용 부팅 진입점이 생겼다고 결론 내릴 수 없습니다.
- BootImagePackage는 이름에 'Boot'가 들어가지만, 내부에 포함된 커널 및 KIP 변경을 곧바로 BootROM 우회나 초기 부팅 취약점과 동일시하면 안 됩니다.
- 이 변경들은 주로 시스템이 이미 실행된 뒤의 커널·서비스 보안 경계에 관한 내용으로 해석하는 것이 타당합니다.

## 연구상 해석
1. 공식 릴리스 노트만으로는 23.6.0에서 부팅 보안이 변경되었는지 판단할 수 없습니다.
2. SwitchBrew의 구체적 변경 기록은 커널 및 FS 보안 강화 내용을 보여주지만, Mariko의 초기 BootROM 경로에 대한 새로운 취약점 근거는 아닙니다.
3. 기존 Mariko 부팅 제약은 시스템 펌웨어 숫자만의 문제가 아니라 하드웨어 세대 및 BootROM 차이와 관련됩니다.
4. 공개된 연구의 다른 펌웨어 버전 결과를 23.6.0의 직접 검증 결과로 취급하지 않습니다.

## 현재 결론
- 23.6.0의 공식 변경 설명: 확인 완료
- BootImagePackage 내부 Kernel/FS/Loader/PM 변경: 공개 분석 자료에서 확인
- 해당 변경이 Mariko BootROM 진입 경로를 바꿨는지: 근거 없음 / 미확인
- 23.6.0 순정 Mariko에서 무모드칩 부팅 가능 여부: 미확인 / 재현 사례 확인 안 됨
- 이 펌웨어에서 Android 부팅 성공: 확인되지 않음

## 다음 조사
- BootROM, BCT, package1 및 package2의 역할을 공개 자료 수준에서 구분
- 23.6.0에서 업데이트된 package2와 초기 BootROM 사이에 직접적인 관계가 있는지 확인
- 23.6.0을 직접 대상으로 한 Mariko 부팅 연구의 재현 결과 확인

## 참고 자료
- Nintendo Korea — 본체 업데이트: https://support.nintendo.com/kr/switch/system_update/index.html
- SwitchBrew — 23.6.0 변경 기록: https://www.switchbrew.org/wiki/23.6.0
- SwitchBrew — 23.5.0 변경 기록: https://www.switchbrew.org/wiki/23.5.0
