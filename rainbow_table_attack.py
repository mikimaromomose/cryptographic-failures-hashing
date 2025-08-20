#!/usr/bin/env python3
"""
レインボーテーブル攻撃デモ（OWASP A02:2021 デモ用）

このスクリプトはレインボーテーブル攻撃でパスワードをクラックするデモを実行します。
"""

import time
from hashers import CurrentHasher


def generate_rainbow_table(password_list: list) -> dict:
    """
    レインボーテーブルを生成
    
    Args:
        password_list: パスワードのリスト
    
    Returns:
        ハッシュ値からパスワードへのマッピング辞書
    """
    print(f"📚 レインボーテーブルを生成中...")
    print(f"📋 パスワード数: {len(password_list):,}")
    
    start_time = time.time()
    rainbow_table = {}
    
    for i, password in enumerate(password_list, 1):
        hash_value = CurrentHasher.hash(password)
        rainbow_table[hash_value] = password
        
        # 進捗表示（100件ごと）
        if i % 100 == 0:
            elapsed = time.time() - start_time
            rate = i / elapsed if elapsed > 0 else 0
            progress = i / len(password_list) * 100
            print(f"進捗: {i:,}/{len(password_list):,} ({progress:.1f}%) - "
                  f"速度: {rate:.0f} ハッシュ/秒")
    
    elapsed = time.time() - start_time
    print(f"✅ レインボーテーブル生成完了: {len(rainbow_table):,} エントリ")
    print(f"⏱️  生成時間: {elapsed:.3f}秒")
    print(f"⚡ 生成速度: {len(rainbow_table)/elapsed:.0f} ハッシュ/秒")
    
    return rainbow_table


def rainbow_table_attack(target_hash: str, rainbow_table: dict) -> tuple:
    """
    レインボーテーブル攻撃を実行
    
    Args:
        target_hash: クラック対象のハッシュ値
        rainbow_table: 事前計算されたハッシュテーブル
    
    Returns:
        (見つかったパスワード, 検索時間) または (None, 検索時間)
    """
    print(f"🌈 レインボーテーブル攻撃開始...")
    print(f"🎯 ターゲットハッシュ: {target_hash}")
    print(f"📚 テーブルサイズ: {len(rainbow_table):,} エントリ")
    print("-" * 50)
    
    start_time = time.time()
    
    # ハッシュテーブルで直接検索
    if target_hash in rainbow_table:
        password = rainbow_table[target_hash]
        elapsed = time.time() - start_time
        print(f"🎯 HIT! パスワードが見つかりました: '{password}'")
        print(f"⚡ 検索時間: {elapsed:.6f}秒（ハッシュテーブルルックアップ）")
        return password, elapsed
    else:
        elapsed = time.time() - start_time
        print(f"❌ パスワードが見つかりませんでした")
        print(f"⚡ 検索時間: {elapsed:.6f}秒（ハッシュテーブルルックアップ）")
        return None, elapsed


def demo_rainbow_table_attack():
    """
    レインボーテーブル攻撃デモのメイン関数
    """
    print("=" * 60)
    print("🌈 レインボーテーブル攻撃デモ")
    print("=" * 60)
    
    # ハッシャー情報を表示
    hasher_info = CurrentHasher.get_info()
    print(f"🔧 使用ハッシャー: {hasher_info['name']}")
    print(f"📝 アルゴリズム: {hasher_info['algorithm']}")
    print(f"🧂 ソルト使用: {'はい' if hasher_info['salt_used'] else 'いいえ'}")
    print(f"🔄 反復回数: {hasher_info['iterations']:,}回")
    print(f"📋 説明: {hasher_info['description']}")
    print()
    
    # よく使われるパスワードリスト
    password_list = [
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
    
    # レインボーテーブルを生成
    rainbow_table = generate_rainbow_table(password_list)
    print()
    
    # テストケース
    test_cases = [
        "password",
        "123456", 
        "admin",
        "secret123",
        "qwerty",
        "test123",
        "demo",
        "user123",
    ]
    
    success_count = 0
    total_search_time = 0
    
    for i, test_password in enumerate(test_cases, 1):
        print(f"🧪 テストケース {i}: '{test_password}'")
        
        # パスワードをハッシュ化
        target_hash = CurrentHasher.hash(test_password)
        
        # レインボーテーブル攻撃を実行
        found_password, search_time = rainbow_table_attack(target_hash, rainbow_table)
        
        if found_password:
            success_count += 1
            total_search_time += search_time
            print(f"✅ 成功: '{found_password}' (期待値: '{test_password}')")
        else:
            print(f"❌ 失敗: パスワードが見つかりませんでした")
        
        print("-" * 40)
    
    # 結果サマリー
    print(f"\n📊 レインボーテーブル攻撃結果サマリー")
    print(f"=" * 40)
    print(f"🎯 成功したテストケース: {success_count}/{len(test_cases)}")
    print(f"⚡ 総検索時間: {total_search_time:.6f}秒")
    print(f"📈 平均検索時間: {total_search_time/success_count:.6f}秒" if success_count > 0 else "📈 平均検索時間: N/A")
    
    if success_count > 0:
        print(f"\n⚠️  脆弱性が確認されました！")
        print(f"🔴 レインボーテーブル攻撃により {success_count} 個のパスワードがクラックされました")
        print(f"🔴 平均 {total_search_time/success_count:.6f} 秒でパスワードが破られました")
        print(f"🔴 ソルトなしのハッシュ化は事前計算攻撃に弱いです！")
    else:
        print(f"\n✅ レインボーテーブル攻撃に対して耐性があります")


def demo_table_size_impact():
    """
    テーブルサイズが与える影響のデモ
    """
    print(f"\n" + "=" * 60)
    print("📊 テーブルサイズの影響デモ")
    print("=" * 60)
    
    # 異なるサイズのパスワードリスト
    password_lists = [
        ("小規模", ["password", "123456", "admin", "test"]),
        ("中規模", ["password", "123456", "admin", "test", "secret", "qwerty", "demo", "user", "guest", "root"]),
        ("大規模", ["password", "123456", "admin", "test", "secret", "qwerty", "demo", "user", "guest", "root", 
                   "master", "dragon", "monkey", "letmein", "welcome", "shadow", "michael", "jordan", "superman", "batman"]),
    ]
    
    test_password = "admin"
    target_hash = CurrentHasher.hash(test_password)
    
    print(f"🎯 テストパスワード: '{test_password}'")
    print(f"🔍 ターゲットハッシュ: {target_hash}")
    print()
    
    for size_name, password_list in password_lists:
        print(f"📚 {size_name}テーブル ({len(password_list)} エントリ)")
        
        # レインボーテーブルを生成
        start_time = time.time()
        rainbow_table = generate_rainbow_table(password_list)
        generation_time = time.time() - start_time
        
        # 攻撃を実行
        found_password, search_time = rainbow_table_attack(target_hash, rainbow_table)
        
        if found_password:
            print(f"✅ 成功: '{found_password}'")
        else:
            print(f"❌ 失敗")
        
        print(f"📊 生成時間: {generation_time:.3f}秒")
        print(f"⚡ 検索時間: {search_time:.6f}秒")
        print("-" * 30)


if __name__ == "__main__":
    print("🚨 OWASP A02:2021 - レインボーテーブル攻撃デモ")
    print("⚠️  このデモは教育目的のみです")
    print()
    
    demo_rainbow_table_attack()
    demo_table_size_impact()
    
    print(f"\n" + "=" * 60)
    print("📚 学習ポイント")
    print("=" * 60)
    print("1. ソルトなしのハッシュ化はレインボーテーブル攻撃に弱い")
    print("2. 事前計算されたハッシュテーブルで即座にクラック可能")
    print("3. 同じパスワードは常に同じハッシュ値になる")
    print("4. ソルトを使用することで事前計算攻撃を防止できる")
    print("5. 適切なパスワードハッシュ化は各パスワードに固有のソルトを使用する")
