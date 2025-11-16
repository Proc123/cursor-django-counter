# 個人日記システム

個人用の日記アプリケーションです。Djangoで開発されており、ユーザー認証、CRUD機能、全文検索、タグ機能などを提供します。

## 機能

### 基本機能
- ✅ **ユーザー認証**: 登録、ログイン、ログアウト
- ✅ **日記のCRUD**: 作成、一覧表示、詳細表示、編集、削除
- ✅ **作成日の降順表示**: 最新の日記が上に表示されます
- ✅ **起床・就寝時刻の記録**: 1日の睡眠/生活リズムを可視化
- ✅ **タグ機能**: カンマ区切りでタグを追加可能
- ✅ **全文検索**: タイトルと本文から検索可能
- ✅ **CSRF安全化**: Djangoの標準CSRF保護を使用
- ✅ **Bootstrap UI**: モダンでレスポンシブなUI

### 非機能要件
- ✅ SQLiteデータベース使用
- ✅ 開発サーバーで動作確認
- ✅ pytest/簡易テスト実装（Djangoテストフレームワーク使用）

## セットアップ

### 1. 依存関係のインストール

```bash
pip install django
```

### 2. マイグレーション（既に実行済み）

```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. スーパーユーザー作成（オプション）

管理画面にアクセスする場合：

```bash
python manage.py createsuperuser
```

## 使用方法

### 開発サーバーの起動

#### 方法1: バッチファイルを使用（Windows推奨）

プロジェクトフォルダで `start_server.bat` をダブルクリックするか、コマンドプロンプトで実行：

```cmd
start_server.bat
```

#### 方法2: PowerShellスクリプトを使用

PowerShellで実行：

```powershell
.\start_server.ps1
```

#### 方法3: コマンドラインから直接起動

```bash
python manage.py runserver
```

ブラウザで `http://127.0.0.1:8000/` にアクセスしてください。

### アプリケーションの使用フロー

1. **ユーザー登録**
   - `/register/` にアクセスして新規ユーザーを作成

2. **ログイン**
   - `/login/` にアクセスしてログイン

3. **日記作成**
   - ログイン後、一覧画面から「新規作成」をクリック
   - タイトル、本文、タグを入力して保存

4. **日記一覧**
   - トップページ（`/`）で自分の日記一覧を表示
   - 検索ボックスでタイトル/本文を検索可能
   - タグをクリックしてタグでフィルタリング可能

5. **日記の編集・削除**
   - 詳細ページから「編集」「削除」ボタンをクリック

## テスト

```bash
python manage.py test diary_app
```

9つのテストケースが実行され、以下を確認します：
- 日記の作成
- 日記一覧表示
- 日記詳細表示
- 日記編集
- 日記削除
- 全文検索機能
- タグ機能
- 作成日の降順表示
- ユーザー認証

## 技術スタック

- **バックエンド**: Django 5.2.5
- **データベース**: SQLite3
- **フロントエンド**: Bootstrap 5.3.0
- **アイコン**: Bootstrap Icons
- **テスト**: Django TestCase

## ファイル構造

```
diary_app/
├── models.py          # Diaryモデル
├── views.py           # ビュー関数
├── forms.py           # フォーム
├── urls.py            # URL設定
├── admin.py           # 管理画面設定
├── tests.py           # テスト
└── templates/
    └── diary_app/
        ├── base.html              # ベーステンプレート
        ├── login.html             # ログインページ
        ├── register.html          # 登録ページ
        ├── diary_list.html        # 一覧ページ
        ├── diary_detail.html      # 詳細ページ
        ├── diary_form.html        # 作成/編集フォーム
        └── diary_confirm_delete.html  # 削除確認ページ
```

## セキュリティ

- CSRF保護: Djangoの標準ミドルウェアを使用（`django.middleware.csrf.CsrfViewMiddleware`）
- 認証必須: 日記関連の全機能で`@login_required`デコレータを使用
- 権限チェック: 各ユーザーは自分の日記のみアクセス可能

## 今後の拡張

- Docker化
- 画像アップロード機能
- カテゴリ機能




