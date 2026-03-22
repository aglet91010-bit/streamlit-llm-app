import streamlit as st
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()

st.title("専門家に相談できるLLMアプリ")
st.write("入力フォームに質問を入力し、専門家の種類を選んで送信してください。")
st.write("選択した専門家としてLLMが回答します。")

def get_llm_response(user_input: str, expert_type: str) -> str:
    if expert_type == "栄養士":
        system_prompt = (
            "あなたは管理栄養士です。"
            "食事、栄養バランス、健康的な生活習慣について、"
            "初心者にもわかりやすく丁寧に回答してください。"
        )
    else:
        system_prompt = (
            "あなたはプログラミング講師です。"
            "Pythonやプログラミング学習について、"
            "初心者にもわかりやすく丁寧に回答してください。"
        )

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_input),
    ]

    response = llm.invoke(messages)
    return response.content

expert_type = st.radio(
    "専門家の種類を選んでください。",
    ["栄養士", "プログラミング講師"]
)

user_input = st.text_input("質問を入力してください。")

if st.button("送信"):
    if user_input:
        with st.spinner("回答を生成中です..."):
            try:
                answer = get_llm_response(user_input, expert_type)
                st.write("### 回答結果")
                st.write(answer)
            except Exception as e:
                st.error(f"エラーが発生しました: {e}")
    else:
        st.warning("質問を入力してください。")