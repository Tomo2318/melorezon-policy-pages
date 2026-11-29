# melorezon 公開ページ

## 概要

このフォルダーは、melorezonのマーケティング、サポート、プライバシーポリシー、利用規約を配信する独立した静的サイトです。閲覧時にサーバー処理や外部ライブラリを必要とせず、GitHub Actionsのビルド時に公開用の値をHTMLへ埋め込んでGitHub Pagesへ公開できます。

```mermaid
flowchart LR
    Source["このフォルダー"] -->|内容をコピー| PagesRepo["公開用リポジトリのルート"]
    PagesRepo -->|Actions Variablesを埋め込み| Build["GitHub Actions"]
    Build -->|静的HTMLをデプロイ| Website["GitHub Pages"]
```

## 公開方法

1. このフォルダーの**中身**を、公開用リポジトリのルートへコピーします。
2. `Settings` → `Secrets and variables` → `Actions` → `Variables`で次の変数を設定します。
   - `MELOREZON_SUPPORT_EMAIL`（必須）: 公開する問い合わせ先。現在の仮アドレスを使う場合は`support@example.com`を設定し、後からこの変数だけを更新できます。
3. GitHubの`Settings` → `Pages`で公開元に`GitHub Actions`を選びます。
4. `main`へpushするか、Actionsから`Publish GitHub Pages`を手動実行します。
5. デプロイ後、マーケティングページと各ポリシーへのリンクが開けることを確認します。

ページ間のリンクは相対パスです。プロジェクトサイトのサブパスに配置しても、リンク先を変更せず利用できます。GitHub Actionsは`build_site.py`でHTMLを生成してからデプロイします。メールアドレスは生成後のHTMLに含まれる公開情報です。秘密情報をActions Variablesに設定しないでください。

ヘッダーのブランドマークとfaviconは同じ`favicon.svg`を使い、アプリの三本バーアイコンに揃えています。

## 差し替え・運用メモ

- 問い合わせ先を変更するときは、HTMLを編集せずActions Variablesを更新して再デプロイします。
- `privacy.html`の保存期間、広告の提供条件、外部サービスの利用条件は、実際の運用に合わせて更新します。
- `terms.html`の準拠法・裁判管轄や、投稿コンテンツの利用許諾範囲は、運用方針に合わせて確認します。このサイトは法的助言を提供するものではありません。

Pagesのビルドは`MELOREZON_SUPPORT_EMAIL`が未設定または不正な場合に失敗します。
