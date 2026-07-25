import streamlit as st
from auth import get_auth_url, get_token_from_code

st.title("App with Entra ID")

# streamlitの機能を使ってquery_paramsを取得
# http://localhost:8501?code=0.AVYApLw3y8Pz...... URLのパラメータを取得。
query_params = st.query_params

# ===== ログイン前 =====
# streamlitのセッションログイン判定
if "token" not in st.session_state:

    # callbackでcodeが返ってきた場合
    if "code" in query_params:
        # この一文で下記を実行してくれる。
        # /tokenエンドポイントへのPOST
        #  EntraIDがコードを検証、access_token発行
        #  id_token（JWT)の発行
        #  id_tokenのデコード
        #  id_token_claimsの作成
        result = get_token_from_code(query_params["code"])

        if "access_token" in result:
            # セッションステートの「token」というところに、アクセストークンを保存。
            # セッションステートの中身には、好きなキーで値保存できる　
            # st.session_state["favorite_candy"] = "ハイチュウ"
            st.session_state["token"] = result
            st.query_params.clear()
            # returnすると、app.pyの先頭からもう一度実行する
            st.rerun()

        else:
            st.error("認証失敗")

    else:
        auth_url = get_auth_url()
        st.link_button("Microsoftでログイン", auth_url)

# ===== ログイン後 =====
else:
    result = st.session_state["token"]

    st.success("ログイン成功 🪄")
    # ここで取得している情報は、MicrosoftGraphAPIのUser.Readから得た情報ではなくて、IDトークンから得た名前である。
    name = result.get("id_token_claims", {}).get("name", "unknown user")

    st.write(f"こんにちは {name} さん 👋")