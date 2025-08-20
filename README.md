# Cryptographic Failures - Hashing Demo

OWASP A02:2021 - 暗号化の失敗 ハッシュ化デモ

このプロジェクトは、脆弱なパスワードハッシュ化とセキュアなパスワードハッシュ化の違いを実演するためのシンプルなコマンドラインツールです。

## ⚠️ 重要な警告

**このプロジェクトは教育目的のみで作成されています。本番環境では絶対に使用しないでください。**

## ブランチ構成

- **main**: 脆弱なハッシュ化（SHA-1、ソルトなし、反復なし）
- **secure-version**: セキュアなハッシュ化（bcrypt、PBKDF2、Argon2）

## 攻撃手法

1. **辞書攻撃** (`dictionary_attack.py`)
2. **ブルートフォース攻撃** (`brute_force_attack.py`)
3. **レインボーテーブル攻撃** (`rainbow_table_attack.py`)
4. **パフォーマンス比較** (`performance_comparison.py`)

## セットアップ

```bash
# 依存関係のインストール
pip install -r requirements.txt
```

## 使用方法

```bash
# 辞書攻撃デモ
python dictionary_attack.py

# ブルートフォース攻撃デモ
python brute_force_attack.py

# レインボーテーブル攻撃デモ
python rainbow_table_attack.py

# パフォーマンス比較デモ
python performance_comparison.py
```

## 学習目的

- 脆弱なパスワードハッシュ化の危険性
- 適切なパスワードハッシュ化の重要性
- 各種攻撃手法の理解
- OWASP A02:2021の実践的理解

## 参考資料

- [OWASP Top 10 2021](https://owasp.org/Top10/)
- [OWASP A02:2021 - Cryptographic Failures](https://owasp.org/Top10/A02_2021-Cryptographic_Failures/)
- [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
