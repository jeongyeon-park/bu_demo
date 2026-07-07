# browser-use 맛보기

AI가 브라우저를 열어 웹 작업을 대신 해주는 예제입니다.
(예제 작업: Hacker News 상위 글 5개 제목 가져오기 — 로그인/개인정보 불필요)

## 준비 (이미 완료됨)

- 가상환경 `venv` 생성 완료
- `browser-use` 설치 완료
- 크롬 브라우저 사용 (이미 설치돼 있음)

## 실행 순서

### 1. API 키 넣기

`.env` 파일을 열어서 `ANTHROPIC_API_KEY=` 뒤에 본인 키를 붙여넣습니다.

- Claude 키 발급: https://console.anthropic.com  (Settings → API Keys)
- GPT 키를 쓰려면 `.env`에서 `OPENAI_API_KEY=` 줄의 `#`을 지우고 키를 넣으세요.

> ⚠️ API 키는 비밀번호 같은 거예요. `.env` 파일에만 넣고, 채팅창이나 외부에 붙여넣지 마세요.

### 2. 실행

PowerShell에서 이 폴더로 이동한 뒤:

```powershell
venv\Scripts\python.exe main.py
```

크롬 창이 뜨고, AI가 스스로 사이트에 들어가 작업하는 걸 볼 수 있습니다.
끝나면 결과가 터미널에 출력됩니다.

## 다른 작업 시키기

`main.py` 의 `TASK = "..."` 문장만 바꾸면 됩니다. 자연어로 목표를 쓰세요.

예:
```python
TASK = "네이버에서 '오늘 날씨' 검색하고 결과 요약해줘"
```

## 비용 안내

- browser-use 자체는 무료(오픈소스)입니다.
- 다만 "두뇌"로 쓰는 LLM(Claude/GPT)은 실행할 때마다 API 사용료가 조금 나갑니다.
  간단한 작업은 보통 몇십 원~몇백 원 수준입니다.
