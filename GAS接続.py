import streamlit as st
import requests
import json

# --- 設定 ---
# GASでデプロイしたWebアプリのURLを設定してください
API_URL = "https://script.google.com/macros/s/AKfycbzmrwBAYB8Dr0HdHAZOFvSB0Rv2lhJ3pxxi9ytXfLjZV-ESfOfAwBy7NDorgDnPUd6RWg/exec"

st.title("Google Sheets API テスト (Streamlit版)")

# --- データの追加セクション ---
st.header("データの追加")
with st.form("add_form", clear_on_submit=True):
    name = st.text_input("名前")
    email = st.text_input("メール")
    submit_button = st.form_submit_button("追加")

if submit_button:
    if name and email:
        # POSTリクエストの送信
        payload = {"name": name, "email": email}
        try:
            # GASのWebアプリはリダイレクトされるため、allow_redirects=True（デフォルト）で送信
            response = requests.post(API_URL, data=json.dumps(payload))
            
            if response.status_code == 200:
                st.success("追加に成功しました！")
                st.json(response.json()) # サーバーからのレスポンスを表示
            else:
                st.error(f"エラーが発生しました。ステータスコード: {response.status_code}")
        except Exception as e:
            st.error(f"通信エラー: {e}")
    else:
        st.warning("名前とメールの両方を入力してください。")

# --- データの取得セクション ---
st.header("データの取得")
if st.button("スプレッドシートから取得"):
    try:
        # GETリクエストの送信
        response = requests.get(API_URL)
        
        if response.status_code == 200:
            data = response.json()
            st.subheader("取得結果")
            st.json(data) # 取得したデータを綺麗に表示
        else:
            st.error(f"エラーが発生しました。ステータスコード: {response.status_code}")
    except Exception as e:
        st.error(f"通信エラー: {e}")