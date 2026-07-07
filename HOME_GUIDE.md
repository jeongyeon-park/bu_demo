# 🏠 집에서 browser-use 해보기 가이드

AI가 브라우저를 열어 웹 작업을 대신 해주는 예제입니다.
이 문서만 따라 하면 집 PC에서 처음부터 실행할 수 있어요.

---

## 0. 이 프로젝트가 하는 일

`main.py` 를 실행하면 → 크롬이 자동으로 뜨고 → AI가 스스로 Hacker News에 들어가
상위 글 5개 제목을 뽑아 정리해줍니다. (로그인·개인정보 필요 없음)

`main.py` 의 `TASK = "..."` 문장을 바꾸면 다른 작업도 시킬 수 있어요. (아래 5번 참고)

---

## 1. ✅ 집에서 처음 할 일 (세팅 체크리스트)

> ⚠️ GitHub에서 받은 폴더에는 `venv`(가상환경)와 `.env`(키)가 **없습니다.** (일부러 안 올림)
> 그래서 집에서 아래처럼 새로 만들어야 해요. 어렵지 않아요.

- [ ] **1) Python 3.11 이상 설치 확인**
  ```powershell
  python --version
  ```
  → `Python 3.11.x` 이상이면 OK. 없으면 https://www.python.org 에서 설치.

- [ ] **2) 크롬 브라우저 설치 확인** — 이미 크롬 쓰고 있으면 OK. 없으면 설치.

- [ ] **3) 이 폴더로 이동**
  ```powershell
  cd 받은폴더경로\bu-demo
  ```

- [ ] **4) 가상환경 만들기** (이 프로젝트 전용 파이썬 공간)
  ```powershell
  python -m venv venv
  ```

- [ ] **5) 필요한 패키지 설치** (browser-use 등, 몇 분 걸림)
  ```powershell
  venv\Scripts\python.exe -m pip install -r requirements.txt
  ```

- [ ] **6) API 키 파일 만들기**
  - `.env.example` 파일을 복사해서 이름을 `.env` 로 바꾼다
  - `.env` 를 열어 `ANTHROPIC_API_KEY=` 뒤에 본인 키를 붙여넣는다
  - Claude 키 발급: https://console.anthropic.com → Settings → API Keys
  - (GPT를 쓰려면 `.env` 의 `OPENAI_API_KEY=` 줄 앞 `#` 지우고 키 입력)

  > 🔒 **키는 `.env` 에만.** 채팅·커밋·캡처 어디에도 붙여넣지 마세요.

---

## 2. ▶️ 실행하기

```powershell
venv\Scripts\python.exe main.py
```

→ 크롬 창이 뜨고, AI가 작업하는 게 보이고, 끝나면 결과가 터미널에 출력됩니다.
→ 멈추려면 터미널에서 `Ctrl + C`.

---

## 3. 🧪 테스트 체크리스트 (이게 되면 성공)

- [ ] `python --version` 이 3.11 이상으로 나온다
- [ ] `pip install -r requirements.txt` 가 에러 없이 끝난다
- [ ] `.env` 에 키를 넣었다 (안 넣으면 "설정 필요" 메시지가 뜸 → 정상 반응)
- [ ] `main.py` 실행 시 **크롬 창이 자동으로 뜬다**
- [ ] AI가 Hacker News로 이동해서 글을 읽는다
- [ ] 터미널에 **상위 글 5개 제목**이 정리돼 출력된다
- [ ] `TASK` 문장을 바꿔서 다른 작업도 시켜본다 (아래 예시)

---

## 4. 🐙 GitHub에 올릴 때 주의 (아주 중요)

`.gitignore` 가 이미 `.env` 와 `venv/` 를 제외하도록 돼 있어요.
그래도 **올리기 전에 반드시** 아래로 `.env` 가 안 올라가는지 확인하세요:

```powershell
git status
```
→ 목록에 `.env` 가 **보이면 안 됩니다.** (`.env.example` 만 보여야 정상)

처음 올릴 때:
```powershell
git init
git add .
git status          # .env 가 없는지 눈으로 확인!
git commit -m "browser-use 맛보기 예제"
git remote add origin https://github.com/본인계정/저장소.git
git push -u origin main
```

> ❗ 혹시 실수로 키를 올렸다면, 그 키는 **즉시 폐기(rotate)** 하고 새로 발급하세요.
> GitHub에서 파일만 지워도 커밋 기록에 남아 유출된 것으로 봐야 합니다.

---

## 5. 💡 작업 예시 (`main.py` 의 TASK 를 바꿔보세요)

### 안전하게 해볼 수 있는 것들
```python
# 검색해서 요약
TASK = "네이버에서 '오늘 서울 날씨' 검색하고 결과를 한 줄로 요약해줘"

# 정보 수집
TASK = "https://news.ycombinator.com 에서 상위 10개 글의 제목과 점수를 표로 정리해줘"

# 가격 조회
TASK = "다나와(danawa.com)에서 '무선 마우스' 검색하고 상위 5개 제품명과 가격을 알려줘"

# 위키 조사
TASK = "위키백과에서 '방탈출 카페' 문서를 찾아 핵심 내용을 3줄로 요약해줘"

# 사이트 동작 확인(QA)
TASK = "https://example.com 에 접속해서 페이지 제목과 본문 내용을 알려줘"
```

### ✅ 이런 용도면 문제없어요
- 정보 검색·수집·요약, 가격 비교, 공개 데이터 스크래핑
- 내가 권한 있는 사이트에 글/폼 자동 등록
- 내가 만든 사이트 테스트(QA)

### 🚫 이런 건 하지 마세요
- **선착순 예약/티켓팅을 자동으로 남보다 먼저 낚아채기** (방탈출 포함)
  → 예약 시스템 이용약관 위반, 다른 사람 몫을 자동화로 가로채는 행위
- 로그인 계정/비밀번호/주민번호 등 **개인정보를 코드에 직접 적기**
  → 꼭 필요하면 `.env` 로 분리하고 절대 커밋하지 않기

---

## 6. 🛠️ 문제가 생기면

| 증상 | 해결 |
|---|---|
| `python 을 찾을 수 없음` | Python 재설치 시 "Add to PATH" 체크 |
| `pip install` 이 느리거나 실패 | 인터넷 확인 후 재시도, 회사망이면 방화벽 확인 |
| 모델 관련 에러 (model not found 등) | `.env` 의 `BU_MODEL=` 에 다른 모델명 지정 (예: `claude-opus-4-8`, `gpt-4o`) |
| 크롬 창이 안 뜸 | 크롬이 설치돼 있는지 확인 |
| `ANTHROPIC_API_KEY ... 설정 필요` | `.env` 에 키를 안 넣은 것 — 키 입력 |

에러 메시지가 뜨면 **그 메시지 전체를 복사해두면** 나중에 물어볼 때 빠르게 해결돼요.
(단, 키 값이 메시지에 섞여 있으면 그 부분은 지우고 공유하세요.)

---

## 7. 💰 비용 안내

- browser-use 자체는 **무료**(오픈소스).
- "두뇌"로 쓰는 LLM(Claude/GPT)은 실행할 때마다 API 사용료가 조금 나감.
  간단한 작업은 보통 수십~수백 원 수준. (console에서 사용량 확인 가능)
