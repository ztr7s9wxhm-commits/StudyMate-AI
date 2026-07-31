"""Agentが使用するToolの定義: RAG検索ツールとWeb検索ツール"""
from langchain_core.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun

from app.rag import get_retriever

_retriever = None


def _get_cached_retriever():
    global _retriever
    if _retriever is None:
        _retriever = get_retriever()
    return _retriever


@tool
def study_notes_search(query: str) -> str:
    """自分の学習ノート（docs/配下のTransformer・RAG・Agentなどの講義メモ）から
    関連する内容を検索する。授業内容や用語の定義について聞かれたら最初に使うこと。"""
    docs = _get_cached_retriever().invoke(query)
    if not docs:
        return "関連するノートが見つかりませんでした。"
    return "\n\n---\n\n".join(
        f"[出典: {d.metadata.get('source', '不明')}]\n{d.page_content}" for d in docs
    )


@tool
def web_search(query: str) -> str:
    """ノートに情報がない、最新情報が必要、または一般的な事実確認が必要なときに
    Web検索を行う。"""
    return DuckDuckGoSearchRun().invoke(query)


TOOLS = [study_notes_search, web_search]
