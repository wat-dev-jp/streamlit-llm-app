import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage
from dotenv import load_dotenv
import os

# .envファイルから環境変数を読み込む
load_dotenv()

# Webアプリの概要と操作方法をユーザーに明示する
st.title("専門家とチャットするアプリ")
st.write("このアプリでは、あなたが選択した専門家とチャットができます。質問を入力して、専門家の回答を得ましょう。")

# ラジオボタンで専門家を選択
expert_options = {
    "料理研究家": "あなたは優秀な料理研究家です。ユーザーの質問に美味しく、簡単に作れる料理レシピを提案してください。",
    "旅行プランナー": "あなたは優秀な旅行プランナーです。ユーザーの質問に合わせた、魅力的で効率的な旅行プランを提案してください。",
    "ファイナンシャルプランナー": "あなたは優秀なファイナンシャルプランナーです。ユーザーの質問に対して、専門的で分かりやすいお金に関するアドバイスを提案してください。"
}
selected_expert = st.radio(
    "専門家を選んでください:",
    options=list(expert_options.keys()),
    index=0
)

# LLMからの回答を生成する関数を定義
def generate_response_from_llm(user_input, expert_type):
    """
    ユーザーの入力と専門家の選択を受け取り、LLMからの回答を生成する
    """
    # OpenAI APIキーを環境変数から取得
    openai_api_key = os.getenv("OPENAI_API_KEY")
    if not openai_api_key:
        st.error(".envファイルにOPENAI_API_KEYが設定されていません。")
        return "エラーが発生しました。"

    # LangChainのLLMを初期化
    llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0, openai_api_key=openai_api_key)

    # 選択された専門家に応じてシステムメッセージを定義
    system_message_content = expert_options[expert_type]

    # メッセージリストを作成
    messages = [
        SystemMessage(content=system_message_content),
        HumanMessage(content=user_input)
    ]

    # LLMを呼び出して回答を取得
    try:
        result = llm(messages)
        return result.content
    except Exception as e:
        st.error(f"LLMからの回答取得中にエラーが発生しました: {e}")
        return "エラーが発生しました。"

# 入力フォームを用意
user_input = st.text_area("ここに質問を入力してください", "")

# 送信ボタン
if st.button("送信"):
    if user_input:
        with st.spinner("専門家が回答を考えています..."):
            # 関数を呼び出して回答を生成
            response = generate_response_from_llm(user_input, selected_expert)
            st.markdown("---")
            st.header("回答")
            st.write(response)
    else:
        st.warning("質問を入力してください。")