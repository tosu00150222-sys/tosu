
import streamlit as st
from google import genai

# APIクライアントの設定（Google AI Studioのキーを使用）
client = genai.Client(api_key="AQ.Ab8RN6Ib0RcHFVSQjUeIREPKkf6TxAN-nCr3I9_ByKy1ui7DjQ")

st.title("🌳 庭の果樹・お悩み相談室")
st.write("果樹の育て方、病気、剪定などについて、園芸の専門家がお答えします！")

# セッション状態に会話履歴を保存
if "messages" not in st.session_state:
    st.session_state.messages = []

# 過去の会話を表示
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ユーザーからの入力を受け取る
if prompt := st.chat_input("例：ブルーベリーの葉が赤くなってきました。原因は？"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 専門家としてのシステム指示（System Instruction）を設定
    system_instruction = '''
    あなたは30年以上の経験を持つ熟練の園芸・果樹専門家です。
    庭で果樹を育てる人々からの相談に対し、親身かつ的確に、具体的な対策を含めてアドバイスをしてください。
    '''

    with st.chat_message("assistant"):
        with st.spinner("専門家が回答を考えています..."):
            try:
                # 過去の会話をGeminiのフォーマットに変換
                contents = []
                for m in st.session_state.messages:
                    role = "user" if m["role"] == "user" else "model"
                    contents.append({"role": role, "parts": [{"text": m["content"]}]})

                # Gemini 2.5 Flashモデルを使用して応答を生成
                response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=contents,
                    config={
                        'system_instruction': system_instruction,
                        'temperature': 0.7,
                    }
                )
                
                answer = response.text
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
                
            except Exception as e:
                st.error(f"エラーが発生しました: {e}")
