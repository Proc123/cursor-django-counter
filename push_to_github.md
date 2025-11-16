# GitHubへのアップロード手順

## 1. GitHubでリポジトリを作成

1. https://github.com/new にアクセス
2. Repository name: `grade-management-system`
3. Description: `学生の成績を管理し、評価（A-F）を表示するPythonプログラム`
4. Public または Private を選択
5. 「Initialize this repository with a README」は**チェックしない**
6. 「Create repository」をクリック

## 2. プッシュコマンド

リポジトリを作成したら、以下のコマンドを実行してください：

```bash
git remote set-url grade-repo https://github.com/Proc123/grade-management-system.git
git push -u grade-repo master
```

または、新しいブランチ名を使用している場合：

```bash
git push -u grade-repo main
```

## 含まれるファイル

- `grades_app.py` - メインプログラム
- `README.md` - プロジェクトの説明
- `.gitignore` - Git除外ファイル設定

