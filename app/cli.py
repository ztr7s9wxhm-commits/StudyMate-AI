"""CLIチャットループ: ユーザーが 'exit' と入力するまで対話を継続する"""
from app.agent import build_agent_executor


def main():
    print("=== StudyMate AI (RAG + Agent) ===")
    print("学習ノートやAI関連の質問をどうぞ。終了するには 'exit' と入力してください。\n")

    agent = build_agent_executor()
    messages = []

    while True:
        try:
            user_input = input("あなた: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n終了します。")
            break

        if user_input.lower() in ("exit", "quit", "終了"):
            print("終了します。")
            break
        if not user_input:
            continue

        messages.append({"role": "user", "content": user_input})
        result = agent.invoke({"messages": messages})
        messages = result["messages"]
        answer = messages[-1].content
        print(f"\nStudyMate: {answer}\n")


if __name__ == "__main__":
    main()
