# msal-auth

Microsoft Entra ID（旧 Azure AD）認証を実装したStreamlitアプリです。

## 概要

MSAL（Microsoft Authentication Library）を利用して、
Microsoftアカウントによるログイン認証を実装しています。

認証後、ログインしたユーザー情報を取得して表示します。


## 動作イメージ

Microsoftログイン後、

🪄 認証が完了しました！

こんにちは ○○さん

と表示されます。


## 実装内容

- Microsoft Entra ID 認証
- MSALによるログイン処理
- 認証済みユーザー情報の取得
- StreamlitによるWeb UI

## 技術スタック

- Python
- Streamlit
- MSAL
- Microsoft Entra ID

## 今後の拡張予定

- Microsoft Graph API連携
- ユーザーグループ取得
- 権限管理
- 認証付きRAGアプリへの発展

## 開発環境

Python 3.11.8