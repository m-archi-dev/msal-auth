import os
import msal
from dotenv import load_dotenv

load_dotenv()

CLIENT_ID = os.getenv("CLIENT_ID")
TENANT_ID = os.getenv("TENANT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
REDIRECT_URI = os.getenv("REDIRECT_URI")

AUTHORITY = f"https://login.microsoftonline.com/{TENANT_ID}"
# SCOPEの種類は他にもたくさんある
# Mail.Read, Calendars.Read, Files.Readなど
SCOPE = ["User.Read"]

def build_msal_app():
    # MSALのクライアント（認証担当）を作る関数
    return msal.ConfidentialClientApplication(
        CLIENT_ID,
        authority=AUTHORITY,
        client_credential=CLIENT_SECRET
    )

def get_auth_url():
    app = build_msal_app()
    # このアプリはUser.Read権限が欲しいですとMicrosoftにリクエストしてる
    # そのため発行されたaccess_tokenにはUser.Read権限を持っている
    # こんなURLが返ってくる
    # https://login.microsoftonline.com/...
    # ?client_id=xxxx
    # &response_type=code　⭐️認証が終わったら、認可コードを返してください。の意味
    # &redirect_uri=http://localhost:8501
    return app.get_authorization_request_url(
        SCOPE,
        redirect_uri=REDIRECT_URI
    )

def get_token_from_code(auth_code):
    app = build_msal_app()
    #   MSAL内部で
    #     1. /tokenへPOST
    #     2. code検証
    #     3. access_token取得
    #     4. id_token(JWT)取得
    #     5. JWTデコード
    #     6. id_token_claims生成
    #   を自動実施。
    # - result辞書を返却。
    return app.acquire_token_by_authorization_code(
        auth_code,
        scopes=SCOPE,
        redirect_uri=REDIRECT_URI
    )