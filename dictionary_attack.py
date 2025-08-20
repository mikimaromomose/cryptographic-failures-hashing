#!/usr/bin/env python3
"""
辞書攻撃デモ（OWASP A02:2021 デモ用）

このスクリプトは辞書攻撃でパスワードをクラックするデモを実行します。
"""

import time
from hashers import CurrentHasher


def load_common_passwords() -> list:
    """
    よく使われるパスワードのリストを生成
    """
    return [
        "123456", "password", "123456789", "12345678", "12345",
        "qwerty", "abc123", "111111", "123123", "admin",
        "letmein", "welcome", "monkey", "1234567", "1234567890",
        "password123", "Password123!", "qwerty123", "admin123",
        "root", "user", "test", "guest", "demo", "sample",
        "secret", "secret123", "password1", "12345678910",
        "admin1234", "password1234", "qwertyuiop", "asdfghjkl",
        "zxcvbnm", "123456789a", "password12", "admin12345",
        "hello", "world", "test123", "demo123", "user123",
        "pass", "login", "welcome123", "monkey123", "dragon",
        "master", "football", "basketball", "shadow", "michael",
        "jordan", "superman", "batman", "spiderman", "ironman"
    ]


def dictionary_attack(target_hash: str, password_list: list) -> tuple:
    """
    辞書攻撃を実行
    
    Args:
        target_hash: クラック対象のハッシュ値
        password_list: 試行するパスワードのリスト
    
    Returns:
        (見つかったパスワード, 試行回数, 所要時間) または (None, 試行回数, 所要時間)
    """
    print(f"🔍 辞書攻撃開始...")
    print(f"🎯 ターゲットハッシュ: {target_hash}")
    print(f"📋 辞書サイズ: {len(password_list):,} エントリ")
    print("-" * 50)
    
    start_time = time.time()
    
    for i, password in enumerate(password_list, 1):
        # 進捗表示（10件ごと）
        if i % 10 == 0:
            elapsed = time.time() - start_time
            rate = i / elapsed if elapsed > 0 else 0
            progress = i / len(password_list) * 100
            print(f"進捗: {i:,}/{len(password_list):,} ({progress:.1f}%) - "
                  f"速度: {rate:.0f} パスワード/秒")
        
        # パスワードをハッシュ化して比較
        if CurrentHasher.hash(password) == target_hash:
            elapsed = time.time() - start_time
            print(f"\n🎯 HIT! パスワードが見つかりました: '{password}'")
            print(f"⏱️  所要時間: {elapsed:.3f}秒")
            print(f"🔢 試行回数: {i:,}回")
            return password, i, elapsed
    
    elapsed = time.time() - start_time
    print(f"\n❌ パスワードが見つかりませんでした")
    print(f"⏱️  所要時間: {elapsed:.3f}秒")
    print(f"🔢 試行回数: {len(password_list):,}回")
    return None, len(password_list), elapsed


def demo_dictionary_attack():
    """
    辞書攻撃デモのメイン関数
    """
    print("=" * 60)
    print("📚 辞書攻撃デモ")
    print("=" * 60)
    
    # ハッシャー情報を表示
    hasher_info = CurrentHasher.get_info()
    print(f"🔧 使用ハッシャー: {hasher_info['name']}")
    print(f"📝 アルゴリズム: {hasher_info['algorithm']}")
    print(f"🧂 ソルト使用: {'はい' if hasher_info['salt_used'] else 'いいえ'}")
    print(f"🔄 反復回数: {hasher_info['iterations']:,}回")
    print(f"📋 説明: {hasher_info['description']}")
    print()
    
    # よく使われるパスワードリストを読み込み
    password_list = load_common_passwords()
    print(f"📚 辞書を読み込みました: {len(password_list):,} エントリ")
    print()
    
    # テストケース
    test_cases = [
        ("password", "password"),
        ("123456", "123456"),
        ("admin", "admin"),
        ("secret123", "secret123"),
        ("qwerty", "qwerty"),
        ("test123", "test123"),
        ("demo", "demo"),
        ("user123", "user123"),
    ]
    
    success_count = 0
    total_time = 0
    
    for i, (test_password, expected_password) in enumerate(test_cases, 1):
        print(f"🧪 テストケース {i}: '{test_password}'")
        
        # パスワードをハッシュ化
        target_hash = CurrentHasher.hash(test_password)
        
        # 辞書攻撃を実行
        found_password, attempts, elapsed = dictionary_attack(target_hash, password_list)
        
        if found_password:
            success_count += 1
            total_time += elapsed
            print(f"✅ 成功: '{found_password}' (期待値: '{expected_password}')")
        else:
            print(f"❌ 失敗: パスワードが見つかりませんでした")
        
        print("-" * 40)
    
    # 結果サマリー
    print(f"\n📊 辞書攻撃結果サマリー")
    print(f"=" * 40)
    print(f"🎯 成功したテストケース: {success_count}/{len(test_cases)}")
    print(f"⏱️  総所要時間: {total_time:.3f}秒")
    print(f"📈 平均クラッキング時間: {total_time/success_count:.3f}秒" if success_count > 0 else "📈 平均クラッキング時間: N/A")
    
    if success_count > 0:
        print(f"\n⚠️  脆弱性が確認されました！")
        print(f"🔴 辞書攻撃により {success_count} 個のパスワードがクラックされました")
        print(f"🔴 平均 {total_time/success_count:.3f} 秒でパスワードが破られました")
    else:
        print(f"\n✅ 辞書攻撃に対して耐性があります")


if __name__ == "__main__":
    print("🚨 OWASP A02:2021 - 辞書攻撃デモ")
    print("⚠️  このデモは教育目的のみです")
    print()
    
    demo_dictionary_attack()
    
    print(f"\n" + "=" * 60)
    print("📚 学習ポイント")
    print("=" * 60)
    print("1. 脆弱なハッシュ化は辞書攻撃に弱い")
    print("2. ソルトなしのハッシュ化は事前計算攻撃に弱い")
    print("3. 高速すぎるハッシュ化はブルートフォース攻撃に弱い")
    print("4. 適切なパスワードハッシュ化アルゴリズムを使用すべき")
    print("5. 十分な長さのソルトと適切な反復回数が重要")
