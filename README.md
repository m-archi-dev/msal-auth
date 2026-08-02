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


## 環境構築

### 仮想環境の作成

```bash
python3 -m venv .venv
```

### 仮想環境の有効化

```bash
source .venv/bin/activate
```

### 依存パッケージのインストール

```bash
pip install -r requirements.txt
```

### アプリの起動

```bash
streamlit run app.py
```

## 動作確認

以下の環境で動作確認を行いました。

- Python 3.11.8
- 仮想環境（`.venv`）
- `requirements.txt` を使用して依存パッケージをインストール
- Microsoft Entra IDによるログイン認証
- 認証済みユーザー情報の表示を確認