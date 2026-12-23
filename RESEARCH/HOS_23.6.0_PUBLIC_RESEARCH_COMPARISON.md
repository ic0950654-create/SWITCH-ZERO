# HOS 23.6.0 공개 연구 비교 기록

**조사일:** 2026-12-23  
**대상:** 사용자가 확인한 순정 Nintendo Switch V2 / Mariko 후보, HOS 23.6.0  
**범위:** PROJECT ZERO 공개 저장소의 HOS 23.6.0 관련 정적 분석 기록과 23.5.0/23.6.0 펌웨어 비교 진행 상황  
**판정:** 23.6.0 관련 분석 자료는 확인했지만, 순정 Mariko의 무모드칩 코드 실행 진입점이나 재현 가능한 취약점은 확인되지 않았다.

## 1. 조사에서 새로 확인한 점

PROJECT ZERO의 2026-12-13 통합 보고서는 NU1/NU6 후속 자료에서 HOS 23.5.0 및 23.6.0 관련 분석을 언급한다. 단, 이 자료는 외부 연구 저장소의 보고 내용이며 SWITCH-ZERO에서 원본 펌웨어를 독립적으로 재검증한 결과가 아니다.

- 23.5.0/23.6.0 펌웨어 인벤토리: 각각 238개 NCA, 총 크기 차이 +35,328바이트로 보고됨.
- 인벤토리 무결성 검증은 완료로 표시되었지만, 파일별 변경/추가/삭제 비교와 구성요소별 보안 차이 분석은 미완료로 기록됨.
- 보고서 작성자가 제시한 9개 합성 테스트 성공은 펌웨어 취약점 검증이 아니다.

## 2. HOS 23.6.0 브라우저 HTTP 파서

외부 정적 분석 보고서는 23.6.0 `webkit_wkc.nro`의 다음 두 함수 주소를 기록한다.

| 함수 | 23.6.0 ELF VMA | NRO offset |
|---|---:|---:|
| `WKC::HTTPRequest::parseHTTPRequestFromBuffer` | `0x1a47254` | `0x1a472d4` |
| `WKC::HTTPRequest::parseRequestLine` | `0x1a473dc` | `0x1a4745c` |

보고서에서 확인한 요청행 파서는 입력 길이 0을 검사하고, 반복문 인덱스를 전달된 길이와 비교한다. 검토한 해당 루프는 길이 제한이 있는 것으로 평가되었으며, 비교한 23.5.0/23.6.0 경로에서 구체적인 취약 동작은 확인되지 않았다.

**한계:** 간접 디스패치 호출자, 브라우저 페이지에서의 입력 도달성, 실제 Horizon 런타임 동작은 확인되지 않았다. 이 결과는 정적 분석 기록이지 실기기 테스트가 아니다.

## 3. HOS 23.6.0 USB 호스트 구성 디스크립터 파서

외부 보고서는 23.6.0 USB 시스템 모듈의 구성 디스크립터 처리 경로를 분석했다.

- USB 전송 완료 버퍼 요청 크기: `0x10000`
- 구성 디스크립터 헤더 최소 길이: 9바이트
- 전체 길이 필드와 전달된 길이 일치 검사
- 하위 디스크립터의 길이가 남은 데이터 범위 안에 있는지 검사
- 인터페이스 디스크립터 길이 9바이트 확인
- 엔드포인트 디스크립터 최소 길이 7바이트 확인
- 검증된 길이를 할당 크기와 복사 길이에 동일하게 전달하는 경로 확인

검토된 함수들에서는 구체적인 범위 초과 읽기/쓰기나 길이 불일치 취약점이 확인되지 않았다.

**한계:** 컨트롤러가 반환하는 실제 전송 길이의 보장, 취소/분리 동시성, 모든 후속 파서, 실제 스위치에 비정상 디스크립터를 전달한 결과는 시험되지 않았다. 23.5.0 및 23.0.1의 대응 USB 실행 파일과 비교도 하지 않았다.

## 4. 기타 23.6.0 조사 항목

- NFC/NFP 선택된 복사 경로는 포인터/길이 확인 및 `0xd8` 상한 검사가 보고되었다. 입력 출처와 전체 호출 경로는 미확인이다.
- NIFM/WLAN 분석에서는 DHCP 응답을 처리하는 정확한 파서 및 입력 경로가 식별되지 않았다.
- 따라서 DHCP, NFC/NFP, USB를 통한 취약점은 확인된 것으로 취급하지 않는다.

## 5. 기존 구형 코드 재사용 계획과의 연결

PegaSwitch 등 구형 소프트웨어 진입점의 일반적인 서버/요청 처리 구조는 호스트 측 진단 도구에만 참고한다. 구형 exploit primitive, 메모리 접근, 권한 상승 코드를 Mariko 23.6.0에 이식할 수 있다는 증거는 없다.

현재 SWITCH-ZERO에서 재사용 가능한 안전한 작업은 다음으로 제한한다.

1. 펌웨어 구성요소 인벤토리와 해시 비교
2. 정적 메타데이터와 주소/심볼 비교
3. 합성 데이터 기반 파서 테스트
4. 로컬 진단 서버와 로그 분석

실기기에서 취약 입력을 보내거나 보안 경계를 우회하는 코드는 만들지 않는다.

## 6. 결론과 남은 작업

**확인된 사실:** 23.6.0을 언급하는 외부 정적 분석 보고서가 있으며, 선택된 HTTP 및 USB 디스크립터 파서 경로는 길이 검사를 수행하는 것으로 기록되어 있다.

**확인되지 않은 사실:** 이 경로에서 취약점이 존재한다는 것, 브라우저/USB 입력이 임의 코드 실행으로 연결된다는 것, 순정 Mariko V2에서 무모드칩 부팅이 가능하다는 것.

**다음 우선순위:**
- SWITCH-ZERO의 펌웨어 비교기에 실제 공개 가능한 메타데이터 형식의 입력 예제를 추가한다.
- 23.5.0/23.6.0 인벤토리에서 구성요소별 변경분을 재현 가능한 형태로 비교한다.
- 실제 펌웨어 원본이나 키를 공개 저장소에 올리지 않는다.
- 사용자 기기에서는 업데이트, 파티션 변경, 취약 입력 테스트를 하지 않는다.

## 참고 자료

- PROJECT ZERO 통합 요약: https://github.com/KriskoAdam/project-zero-switch-mariko/blob/main/RESEARCH_SUMMARY.md
- NU1–NU6 통합 작업 요약: https://github.com/KriskoAdam/project-zero-switch-mariko/blob/main/reports/2026-12-13-nu-tasks/NU1-6TaskSummary.md
- 23.6.0 정적 표면 분석: https://github.com/KriskoAdam/project-zero-switch-mariko/blob/main/reports/2026-12-13-independent-review/23.6_static_surface_triage.md
- 23.6.0 USB 호스트 분석: https://github.com/KriskoAdam/project-zero-switch-mariko/blob/main/reports/2026-12-13-independent-review/23.6_usb_host_descriptor_audit.md

## 7. 23.5.0 ↔ 23.6.0 공개 시스템 메타데이터 대조

공개 FuseNCA 데이터베이스의 표에 기록된 시스템 버전 NCA 식별자와 퓨즈 수를 비교했다.

| 항목 | 23.5.0 | 23.6.0 | 해석 |
|---|---|---|---|
| SystemVersion NCA (FAT) 식별자 | `882887ab27c1d9afadefb3760d8b3357` | `b3cd2e79edd66fbeb0470abfbe6e63c6` | 서로 다른 NCA 식별자 |
| SystemVersion NCA (exFAT) 식별자 | `16dc2da330952377f1352832606308d6` | `6066969ccf80a9200910b6f0dfedaa92` | 서로 다른 NCA 식별자 |
| 퓨즈 수 (Prod) | 25 | 25 | 표에 기록된 수는 동일 |

주의: NCA 식별자 문자열은 SHA-256 해시라고 단정할 수 없으므로 비교기 manifest의 `version` 필드에만 기록했고 `sha256`은 null로 두었다. 퓨즈 수는 펌웨어 구성요소의 코드 변경 여부를 알려주지 않는다.

외부 PROJECT ZERO 인벤토리 요약은 두 버전 각각 238개 NCA, 전체 크기 차이 +35,328바이트라고 보고한다. 그러나 이는 집계 수치이며 파일별 변경 목록이 아니다. 따라서 현재 확인 가능한 것은 시스템 버전 NCA 식별자 차이와 퓨즈 수의 동일성뿐이고, 세부 시스템 모듈 변경은 원본별 provenance가 확인된 manifest가 추가로 있어야 비교할 수 있다.

SWITCH-ZERO 비교기용 공개 메타데이터 예제:
- `TOOLS/firmware-compare/examples/hos-23.5.0-public.json`
- `TOOLS/firmware-compare/examples/hos-23.6.0-public.json`

이 예제들은 공개 데이터베이스 항목만 기록한다. 실제 펌웨어 바이너리 해시, 파일별 NCA 목록, 코드 차이 또는 취약점 판정을 포함하지 않는다.


## 8. Switchbrew 23.5.0 ↔ 23.6.0 릴리스 차이 대조

Switchbrew의 공개 버전별 변경 기록을 기준으로 시스템 구성요소의 변경 범위를 정리했다. 이는 공개 변경 로그의 요약이며, 모든 바이너리의 독립 해시 비교는 아니다.

| 영역 | 23.5.0 공개 기록 | 23.6.0 공개 기록 | 현재 해석 |
|---|---|---|---|
| Kernel | 23.5.0 페이지에서 주요 Kernel 변경은 별도 기재되지 않음 | KSession에 named-port 연결 추적 필드 추가. 특정 세션에서 서버 요청/응답 시 copy/move handle 폐기 | 손상된 프로세스가 sm handle을 누출시키는 경로를 제한하는 보안 강화로 설명됨 |
| FS | 취약점 수정 1건 기록 | Path/FspPath 계열 명령에서 처음 0x300바이트 내 NUL 종료 확인, fsp-srv SetCurrentProcess 1회 제한 및 초기화 여부 확인 추가 | 경로 입력 검증 및 서비스 객체 초기화 순서 강화 |
| Loader / pm | Loader anti-downgrade 목록 변경 등 | fsp-ldr 및 fsp-pr 초기화에서 SetCurrentProcess를 서비스 객체 생성 시 한 번만 호출하도록 변경 | FS 서비스 초기화 규칙과 맞춘 변경 |
| USB | HidGamepad JSON 중심 변경 | Switchbrew 23.6.0 변경 요약에는 USB sysmodule 변경이 별도로 기재되지 않음 | USB 전체가 동일하다는 뜻은 아님. 선택한 23.6.0 USB descriptor parser 정적 감사는 취약점 미확인 |
| BrowserDll / WebKit | 23.5.0 BrowserDll 비교 보고서는 23.0.0→23.5.0에서 1,574개 중 18개 파일 변경을 기록 | BrowserDll buildinfo 및 webkit_wkc NRO가 업데이트됨 | 23.5.0→23.6.0 파일별 변경 목록/해시는 아직 완성되지 않음 |
| SSL / ERPT | 23.5.0 변경 목록에 이번 조사 범위의 직접 비교 정보 없음 | ssl 및 erpt sysmodule 업데이트 | 바이너리별 diff 및 보안 영향은 미확인 |
| systemWeb / openWeb / LibAppletOff | 이번 대조에서 세부 변경 근거 미확보 | 관련 Applet 및 SystemData가 업데이트됨 | 변경 파일과 동작 영향은 추가 조사 필요 |
| BootImagePackage | BCT/Package1/Package2 및 관련 KIP 갱신 기록 | Package2, Kernel, FS, Loader, pm 갱신 | 부팅 구성요소 변경이지만 무모드칩 진입 가능성의 증거는 아님 |

### 8.1 BrowserDll 비교 기준과 한계

PROJECT ZERO의 2026-12-04 BrowserDll 보고서는 HOS 23.0.0과 23.5.0의 BrowserDll 추출 파일 1,574개를 비교해 18개 변경, 추가 0개, 삭제 0개, 동일 1,556개라고 기록한다. 이 보고서는 NetFront/WebKit 구성요소와 인증서 차단목록, 미디어 컨트롤 및 UI 리소스 변경을 분류했지만, 확인된 취약점이나 exploit은 없다고 명시한다.

PROJECT ZERO의 23.6.0 정적 표면 검토는 BrowserDll 내 `webkit_wkc.nro`에 대해 다음 SHA-256을 기록한다.
- 23.5.0: `fb7d856a36a3958ed11b6d64995922895490df34c9da7254a4ddd1e586b13892`
- 23.6.0: `40cd225a745a5c05d1e36520d8d25aa367362c944dc6efae8fc84088d39a40f3`

따라서 이 특정 BrowserDll 하위 바이너리는 서로 다른 바이트임이 확인된다. 그러나 두 해시만으로 함수별 변경점이나 보안 수정 여부를 단정할 수 없다. 선택된 HTTP 파서 경로에 대한 23.5.0/23.6.0 정적 비교에서는 해당 루프의 길이 경계 검사가 확인됐으며, 새 취약점은 보고되지 않았다.

### 8.2 증거 수준

- **공개 변경 기록:** Switchbrew 버전별 페이지에 적힌 변경 요약.
- **외부 정적 분석:** PROJECT ZERO 보고서에 기록된 특정 추출 바이너리의 해시와 정적 코드 관찰.
- **미확인:** 원본 펌웨어 전체에 대한 독립 추출·해시 재계산, 전체 파일별 23.5.0↔23.6.0 diff, 실제 콘솔 런타임 검증, 보안 취약점의 재현.

### 8.3 참고 자료

- Switchbrew 23.5.0: https://www.switchbrew.org/wiki/23.5.0
- Switchbrew 23.6.0: https://switchbrew.org/wiki/23.6.0
- PROJECT ZERO BrowserDll 23.0.0↔23.5.0: https://github.com/KriskoAdam/project-zero-switch-mariko/blob/main/reports/2026-12-04-browserdll-progress-report.md
- PROJECT ZERO 23.6.0 정적 표면 분석: https://github.com/KriskoAdam/project-zero-switch-mariko/blob/main/reports/2026-12-13-independent-review/23.6_static_surface_triage.md

