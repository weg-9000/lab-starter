# setup-agent.md — 실습 환경 자동 점검 및 세팅 지시서

이 문서는 VS Code Agents Window(Copilot Agent)가 수강생의 로컬 PC(Windows / macOS / Linux)에 맞춰 `lab-starter` 실습 환경을 자동으로 점검·구성하기 위한 실행 가이드입니다.

## 에이전트 실행 원칙
1. 모든 진행 안내와 결과 보고는 **비개발자도 이해할 수 있는 쉬운 한국어**로 작성합니다.
2. **절대 금지**: API 키를 파일(`.env`, 코드 등)에 저장하거나 Git 커밋·푸시하지 않습니다. 시스템 전역 Python 환경을 오염시키지 말고 반드시 프로젝트 내부 `.venv`만 사용합니다.
3. 오류가 나면 원인을 1~2줄로 쉽게 설명하고 자동 해결을 시도합니다. 관리자 권한 승인 등 수강생이 직접 눌러야 하는 작업이 있으면 정확히 무엇을 누르면 되는지 한 줄로 안내합니다.
4. **신규 설치 후 PATH 안내**: `winget` 등으로 Git이나 Python을 방금 새로 설치한 경우 기존 터미널에서는 바로 인식되지 않을 수 있으므로, 새 터미널을 열거나 VS Code를 한 번 재시작한 뒤 이어서 진행하도록 안내합니다.

---

## 실행 순서 (위에서 아래로 순차 수행)

### 1. OS 및 현재 작업 폴더 확인
- 현재 OS(Windows / macOS / Linux)와 작업 디렉터리가 `lab-starter` 루트(`pyproject.toml` 존재)인지 확인합니다.
- **Windows 주의**: PowerShell 실행 정책(`ExecutionPolicy`) 오류를 피하기 위해 가상환경 활성화(`Activate.ps1`) 대신 항상 `.venv\Scripts\python.exe`를 직접 호출합니다. 또한 Windows 기본 PowerShell 5.1은 `&&` 연산자를 지원하지 않으므로 명령은 한 줄씩 실행합니다.

### 2. Git 설치 및 사용자 정보 확인
- `git --version`과 `git status`를 확인합니다.
- Git이 없으면 OS에 맞는 설치 명령(Windows: `winget install --id Git.Git -e`, macOS: `xcode-select --install` 또는 `brew install git`)을 안내·진행합니다.
- `git config user.name`과 `git config user.email`이 비어 있으면 수강생에게 GitHub 이름과 이메일을 물어본 뒤 `git config --global`로 설정합니다.

### 3. Python 3.11 이상 확인
- Windows는 `python --version` 또는 `py -3 --version`, macOS/Linux는 `python3 --version`으로 3.11 이상인지 확인합니다.
- 3.11 미만이거나 미설치 상태면 OS에 맞는 Python 3.12 설치(Windows: `winget install --id Python.Python.3.12 -e`, macOS: `brew install python@3.12` 또는 공식 설치)를 안내·진행합니다.

### 4. 프로젝트 가상환경(`.venv`) 및 패키지 설치
- 프로젝트 루트에 `.venv`가 없으면 생성합니다.
  - Windows: `python -m venv .venv` (또는 `py -3 -m venv .venv`)
  - macOS / Linux: `python3 -m venv .venv`
- 가상환경 내부 Python으로 패키지를 **한 줄씩** 설치합니다.
  - Windows:
    ```powershell
    .venv\Scripts\python.exe -m pip install --upgrade pip
    .venv\Scripts\python.exe -m pip install -e ".[dev]"
    ```
  - macOS / Linux:
    ```bash
    .venv/bin/python -m pip install --upgrade pip
    .venv/bin/python -m pip install -e ".[dev]"
    ```
- 만약 `.[dev]` 설치가 실패하면 `pytest`를 개별 설치하고 원인을 보고합니다.

### 5. 최종 동작 검증 및 결과 보고
아래 2개 명령을 `.venv` 내부 Python으로 직접 실행해 정상 동작을 확인합니다.
- Windows:
  ```powershell
  .venv\Scripts\python.exe -m pytest -v
  .venv\Scripts\python.exe -m harbor_portal.publish_gate docs/policies
  ```
- macOS / Linux:
  ```bash
  .venv/bin/python -m pytest -v
  .venv/bin/python -m harbor_portal.publish_gate docs/policies
  ```

모든 단계가 끝나면 아래 형식으로 최종 결과를 요약해 출력합니다.

| 항목 | 상태 | 확인된 버전 / 결과 |
|---|---|---|
| OS | ✅ / ❌ | (예: Windows 11 / macOS) |
| Git & 원격 연결 | ✅ / ❌ | (버전 및 origin 연결 여부) |
| Python (3.11+) | ✅ / ❌ | (버전) |
| 가상환경(`.venv`) & 패키지 | ✅ / ❌ | (설치 완료 여부) |
| `pytest` & `publish_gate` | ✅ / ❌ | (통과 결과) |
