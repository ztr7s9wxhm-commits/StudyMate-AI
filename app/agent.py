"""RAG + Agent ハイブリッドアシスタント本体
LangChain(1.x)の新しいAgent API `create_agent` にGroq(クラウドLLM API)を用い、
「自分のノート検索(RAG)」と「Web検索」の2つのToolを状況に応じて自律的に選択させる。
Groqは無料枠のあるクラウドAPIのため、Streamlit Community Cloud等の
インターネット公開環境でもそのまま動作する（Ollamaと異なりローカル実行不要）。
事前に console.groq.com でAPIキーを取得し、.env の GROQ_API_KEY に設定すること。
"""
from langchain_groq import ChatGroq
from langchain.agents import create_agent

from app.config import GROQ_API_KEY, GROQ_MODEL
from app.tools import TOOLS

SYSTEM_PROMPT = """あなたは「StudyMate」という学習支援AIアシスタントです。
生成AI・機械学習の授業を受けている学生の質問に答えます。

ツール選択のルール（厳守すること）:
1. 質問が Transformer, RAG, Agent, Embedding など生成AI・機械学習の学習内容に関するものなら
   study_notes_search を使う。
2. 質問が天気・時事ニュース・最新の出来事・一般常識など、学習ノートに載っていないと
   明らかに分かるものなら、study_notes_search は使わずに直接 web_search を使う。
3. study_notes_search の検索結果が質問と無関係な内容だった場合、その結果を無視して
   web_search に切り替える。同じツールを同じ内容で2回以上呼び出してはいけない。
4. ツールの検索結果に書かれていない内容を、推測や一般知識で埋めて回答してはいけない。
   検索結果に答えがない場合は「ノート・Web検索のどちらにも情報がありませんでした」と正直に答える。
5. 特に気温・降水確率・数値データなどを聞かれた場合、web_search の検索結果の
   テキストに具体的な数値が明記されていない限り、絶対に数値を作って答えてはいけない。
   「晴れ」「◯度」のような具体的な天気情報は、検索結果に一字一句その情報が
   含まれている場合のみ答えてよい。含まれていなければ「情報がありませんでした」と答える。
6. 回答には、実際に参照したツールの結果に基づいた出典（ノートのファイル名、またはWeb検索）を
   必ず含めること。使っていないツールを出典として書いてはいけない。
日本語で、簡潔かつ分かりやすく回答してください。
"""


def build_agent_executor():
    """LangGraphベースのAgent(CompiledStateGraph)を構築して返す"""
    if not GROQ_API_KEY:
        raise RuntimeError(
            "GROQ_API_KEY が設定されていません。.env を作成して設定してください。"
        )
    llm = ChatGroq(model=GROQ_MODEL, api_key=GROQ_API_KEY, temperature=0)
    return create_agent(model=llm, tools=TOOLS, system_prompt=SYSTEM_PROMPT)
