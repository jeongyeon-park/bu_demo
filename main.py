"""
browser-use 맛보기 예제
────────────────────────────────────────────────────────
브라우저를 열어 Hacker News 상위 글 제목 5개를 가져온다.
(로그인·개인정보 필요 없는 안전한 예제)

실행 방법:
    1) 같은 폴더의 .env 파일에 본인 API 키를 넣는다.
    2) 아래 명령 실행:
         venv\\Scripts\\python.exe main.py
────────────────────────────────────────────────────────
"""

import asyncio
import os

from dotenv import load_dotenv

from browser_use import Agent

# .env 파일에서 API 키 등을 읽어 환경변수로 올린다.
load_dotenv()


# ── 여기가 "AI에게 시키는 일"입니다. 이 문장만 바꾸면 다른 작업을 시킬 수 있어요. ──
TASK = "https://news.ycombinator.com 에 접속해서, 상위 글 5개의 제목을 1~5 번호를 붙여 한국어로 정리해줘."


def build_llm():
    """.env에 들어있는 키를 보고 알맞은 두뇌(LLM)를 고른다.

    - ANTHROPIC_API_KEY 가 있으면 Claude 사용
    - 없고 OPENAI_API_KEY 가 있으면 GPT 사용
    - 모델을 직접 바꾸고 싶으면 .env 의 BU_MODEL 값을 지정
    """
    model = os.getenv("BU_MODEL")  # 비어 있으면 아래 기본값 사용

    if os.getenv("ANTHROPIC_API_KEY"):
        from browser_use import ChatAnthropic

        return ChatAnthropic(model=model or "claude-sonnet-5")

    if os.getenv("OPENAI_API_KEY"):
        from browser_use import ChatOpenAI

        return ChatOpenAI(model=model or "gpt-4o")

    raise SystemExit(
        "\n[설정 필요] .env 파일에 ANTHROPIC_API_KEY 또는 OPENAI_API_KEY 중\n"
        "하나를 넣어주세요. (키 값은 .env 에만 넣고 채팅창에는 붙여넣지 마세요)\n"
    )


async def main():
    llm = build_llm()

    # Agent = browser-use 의 핵심. task(할 일) + llm(두뇌) 을 준다.
    agent = Agent(task=TASK, llm=llm)

    # 실제로 브라우저를 열고 스스로 작업을 수행한다.
    history = await agent.run()

    print("\n" + "=" * 60)
    print("작업 결과")
    print("=" * 60)
    print(history.final_result())
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
