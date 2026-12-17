# G1 정상·실패 그래프 비교

동일 행동과 조건의 정상·실패 그래프를 비교하고 원본 시계열로 결과를 확인합니다.

담당은 **팀원 2·4**입니다. 정상·실패 비교 적격성·차이·후보 근거를 관리합니다.

## 시작하기

Organization 초대 수락과 저장소 접근 확인 후 실행합니다.

```bash
gh auth status
gh repo clone humanoid-motion-lab/g1-graph-comparison
cd g1-graph-comparison
```

WSL2 Ubuntu 또는 Linux x86-64에서 Git, GitHub CLI, uv를 사용합니다. Python 3.12는 uv가 선택합니다.

```bash
uv sync --locked
uv run --locked ruff check .
uv run --locked pytest
```

[시작 프롬프트](docs/START_PROMPT.md)를 저장소 루트의 Codex에 전달합니다. 첫 Issue는 **C01 — A05 비교 입력 및 적격성 검토**로 준비합니다.

[비교 계약과 절차](docs/WORKFLOW.md) · [등록부](configs/registry.toml)

[팀 온보딩](https://github.com/humanoid-motion-lab/.github/blob/main/docs/ONBOARDING.md) · [협업 규칙](https://github.com/humanoid-motion-lab/.github/blob/main/CONTRIBUTING.md) · [인수인계](https://github.com/humanoid-motion-lab/.github/blob/main/docs/HANDOFF.md)
