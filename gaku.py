

import streamlit as st
import requests
import json

st.title("学習管理アプリ")
st.caption("りんさん学習の進捗を管理しましょう！")

nengetu=st.selectbox("年月", ["2026年1月", "2026年2月", "2026年3月"])

# --- 設定 ---
# GASでデプロイしたWebアプリのURLを設定してください
API_URL = "https://script.google.com/macros/s/AKfycbzmrwBAYB8Dr0HdHAZOFvSB0Rv2lhJ3pxxi9ytXfLjZV-ESfOfAwBy7NDorgDnPUd6RWg/exec"


col1_0, col2_0,col3_0 = st.columns([3,1,1])  # 左2、右1の比率
with col1_0:
    

    st.text("チャレンジタッチ！")
    col1_t, col2_t, col3_t, col4_t,col_5_t = st.columns(5)
    with col1_t:
        tat1_t=st.checkbox("t_1")
    with col2_t:
        tat2_t=st.checkbox("t_2")
    with col3_t :
        tat3_t=st.checkbox("t_3")
    with col4_t:
        tat4_t=st.checkbox("t_4")
    with col_5_t:
        tat5_t=st.checkbox("t_5") 
    col6_t, col7_t, col8_t, col9_t,col10_t = st.columns(5)
    with col6_t:
        tat6_t=st.checkbox("t_6")
    with col7_t:
        tat7_t=st.checkbox("t_7")
    with col8_t :
        tat8_t=st.checkbox("t_8")
    with col9_t:
        tat9_t=st.checkbox("t_9")
    with col10_t:
        tat10_t=st.checkbox("t_10")
        
    col11_t, col12_t, col13_t, col14_t,col15_t = st.columns(5)
    with col11_t:   
        tat11_t=st.checkbox("t_11")
    with col12_t:
        tat12_t=st.checkbox("t_12")
    with col13_t :
        tat13_t=st.checkbox("t_13")
    with col14_t:
        tat14_t=st.checkbox("t_14")
    with col15_t:
        tat15_t=st.checkbox("t_15")  
        
    col16_t, col17_t, col18_t, col19_t,col20_t = st.columns(5)
    with col16_t:
        tat16_t=st.checkbox("t_16") 
    with col17_t:
        tat17_t=st.checkbox("t_17")
    with col18_t :
        tat18_t=st.checkbox("t_18")
    with col19_t:
        tat19_t=st.checkbox("t_19") 
    with col20_t:
        tat20_t=st.checkbox("t_20")
    
   
        
        
          

    st.text("考えるプラス！")
    col1_p, col2_p, col3_p, col4_p,col_5_p = st.columns(5)
                                                    

    with col1_p:
        tat1_p=st.checkbox("p_1")
    with col2_p:
        tat2_p=st.checkbox("p_2")
    with col3_p :
        tat3_p=st.checkbox("p_3")
    with col4_p:
        tat4_p=st.checkbox("p_4")
    with col_5_p:
        tat5_p=st.checkbox("p_5")
              
    col6_p, col7_p, col8_p, col9_p,col10_p = st.columns(5)
                            
    with col6_p:
        tat6_p=st.checkbox("p_6")
    with col7_p:
        tat7_p=st.checkbox("p_7")
    with col8_p :
        tat8_p=st.checkbox("p_8")
    with col9_p:
        tat9_p=st.checkbox("p_9")
    with col10_p:
        tat10_p=st.checkbox("p_10")

    col11_p, col12_p, col13_p, col14_p,col15_p = st.columns(5)
                                                    

    with col11_p:
        tat11_p=st.checkbox("p_11")
    with col12_p:
        tat12_p=st.checkbox("p_12")
    with col13_p :
        tat13_p=st.text("") 
    with col14_p:
        tat14_p=st.text("") 
    with col15_p:
    
        col15_p=st.text("")
       

    st.text("中学受験対策！")
    col1_j, col2_j, col3_j, col4_j,col_5_j = st.columns(5)
                                                    

    with col1_j:
        tat1_j=st.checkbox("j_1")
    with col2_j:
        tat2_j=st.checkbox("j_2")
    with col3_j :
        tat3_j=st.checkbox("j_3")
    with col4_j:
        tat4_j=st.checkbox("j_4")
    with col_5_j:
        tat5_j=st.checkbox("j_5")   

    col6_j, col7_j, col8_j, col9_j,col10_j = st.columns(5)
                                                    

    with col6_j:
        tat6_j=st.checkbox("j_6")
    with col7_j:
        tat7_j=st.checkbox("j_7")
    with col8_j :
        tat8_j=st.checkbox("j_8")
    with col9_j:
        tat9_j=st.checkbox("j_9")
    with col10_j:
        tat10_j=st.checkbox("j_10")
        
        
with col2_0:  
    st.text("宿題")
    s_25 =st.checkbox("25日_s")
    s_26 =st.checkbox("26日_s")
    s_27 =st.checkbox("27日_s")
    s_28 =st.checkbox("28日_s")  
    s_29 =st.checkbox("29日_s")
    s_30 =st.checkbox("30日_s")
    s_31 =st.checkbox("31日_s")
    
    s_1 =st.checkbox("1日_s")
    s_2 =st.checkbox("2日_s")
    s_3 =st.checkbox("3日_s")
    s_4 =st.checkbox("4日_s")  
    s_5 =st.checkbox("5日_s")
    s_6 =st.checkbox("6日_s")
    s_7 =st.checkbox("7日_s")
    s_8 =st.checkbox("8日_s")  
    s_9 =st.checkbox("9日_s")
    s_10 =st.checkbox("10日_s")
    s_11 =st.checkbox("11日_s")
    s_12 =st.checkbox("12日_s")
    s_13 =st.checkbox("13日_s")
    s_14 =st.checkbox("14日_s")  
    s_15 =st.checkbox("15日_s")
    s_16 =st.checkbox("16日_s")
    s_17 =st.checkbox("17日_s")
    s_18 =st.checkbox("18日_s")  
    s_19 =st.checkbox("19日_s")
    s_20 =st.checkbox("20日_s")
    s_21 =st.checkbox("21日_s")
    s_22 =st.checkbox("22日_s")
    s_23 =st.checkbox("23日_s")
    s_24 =st.checkbox("24日_s")  
    
    
    
    
    
    
    
    
with col3_0:  
    st.text("公文")
    q_25 =st.checkbox("25日_q")
    q_26 =st.checkbox("26日_q")
    q_27 =st.checkbox("27日_q")
    q_28 =st.checkbox("28日_q")  
    q_29 =st.checkbox("29日_q")
    q_30 =st.checkbox("30日_q")
    q_31 =st.checkbox("31日_q")
    
    q_1 =st.checkbox("1日_q")
    q_2 =st.checkbox("2日_q")
    q_3 =st.checkbox("3日_q")
    q_4 =st.checkbox("4日_q")  
    q_5 =st.checkbox("5日_q")
    q_6 =st.checkbox("6日_q")
    q_7 =st.checkbox("7日_q")
    q_8 =st.checkbox("8日_q")  
    q_9 =st.checkbox("9日_q")
    q_10 =st.checkbox("10日_q")
    q_11 =st.checkbox("11日_q")
    q_12 =st.checkbox("12日_q")
    q_13 =st.checkbox("13日_q")
    q_14 =st.checkbox("14日_q")  
    q_15 =st.checkbox("15日_q")
    q_16 =st.checkbox("16日_q")
    q_17 =st.checkbox("17日_q")
    q_18 =st.checkbox("18日_q")  
    q_19 =st.checkbox("19日_q")
    q_20 =st.checkbox("20日_q")
    q_21 =st.checkbox("21日_q")
    q_22 =st.checkbox("22日_q")
    q_23 =st.checkbox("23日_q")
    q_24 =st.checkbox("24日_q")  
    
# --- データの追加セクション ---
st.header("データの追加")
with st.form("add_form", clear_on_submit=True):
    #name = st.text_input("名前")
    #email = st.text_input("メール")
    submit_button = st.form_submit_button("追加")
    
if submit_button:
    #if name and email:
        # POSTリクエストの送信
    payload = {"name": q_25, "email": q_26}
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
    #else:
    #    st.warning("名前とメールの両方を入力してください。")    
    


#ボタン

a1_btn=st.button("タッチ終了")
a2_btn=st.button("考える終了")


if a1_btn:
    st.text("タッチ終了しました！")   
    st.text(f'チャレンジタッチ: {", ".join(tat)}') 
if a2_btn:
    st.text("考える終了しました！")
    
