#!/usr/bin/env python3
"""
ブルートフォース攻撃デモ（OWASP A02:2021 デモ用）

このスクリプトはブルートフォース攻撃でパスワードをクラックするデモを実行します。
"""

import time
import itertools
import string
from hashers import CurrentHasher


def brute_force_attack(target_hash: str, max_length: int = 4, charset: str = None, timeout: int = 30) -> tuple:
    """
    ブルートフォース攻撃を実行
    
    Args:
        target_hash: クラック対象のハッシュ値
        max_length: 最大文字数
        charset: 使用する文字セット
        timeout: タイムアウト時間（秒）
    
    Returns:
        (見つかったパスワード, 試行回数, 所要時間) または (None, 試行回数, 所要時間)
    """
    if charset is None:
        charset = string.digits + string.ascii_lowercase
    
    print(f"💥 ブルートフォース攻撃開始...")
    print(f"🎯 ターゲットハッシュ: {target_hash}")
    print(f"📏 最大文字数: {max_length}")
    print(f"🔤 文字セット: {charset[:20]}{'...' if len(charset) > 20 else ''}")
    print(f"📊 総組み合わせ数: {sum(len(charset) ** i for i in range(1, max_length + 1)):,}")
    print("-" * 50)
    
    start_time = time.time()
    attempts = 0
    
    for length in range(1, max_length + 1):
        print(f"🔢 {length}文字のパスワードを試行中...")
        
        for combo in itertools.product(charset, repeat=length):
            password = ''.join(combo)
            attempts += 1
            
            # タイムアウトチェック
            elapsed = time.time() - start_time
            if elapsed > timeout:
                print(f"\n⏰ タイムアウト（{timeout}秒）")
                print(f"⏱️  所要時間: {elapsed:.3f}秒")
                print(f"🔢 試行回数: {attempts:,}回")
                return None, attempts, elapsed
            
            # 進捗表示（1000件ごと）
            if attempts % 1000 == 0:
                rate = attempts / elapsed if elapsed > 0 else 0
                print(f"  試行回数: {attempts:,} - 速度: {rate:.0f} パスワード/秒")
            
            # パスワードをハッシュ化して比較
            if CurrentHasher.hash(password) == target_hash:
                elapsed = time.time() - start_time
                print(f"\n🎯 HIT! パスワードが見つかりました: '{password}'")
                print(f"⏱️  所要時間: {elapsed:.3f}秒")
                print(f"🔢 試行回数: {attempts:,}回")
                return password, attempts, elapsed
    
    elapsed = time.time() - start_time
    print(f"\n❌ パスワードが見つかりませんでした")
    print(f"⏱️  所要時間: {elapsed:.3f}秒")
    print(f"🔢 試行回数: {attempts:,}回")
    return None, attempts, elapsed


def demo_brute_force_attack():
    """
    ブルートフォース攻撃デモのメイン関数
    """
    print("=" * 60)
    print("💥 ブルートフォース攻撃デモ")
    print("=" * 60)
    
    # ハッシャー情報を表示
    hasher_info = CurrentHasher.get_info()
    print(f"🔧 使用ハッシャー: {hasher_info['name']}")
    print(f"📝 アルゴリズム: {hasher_info['algorithm']}")
    print(f"🧂 ソルト使用: {'はい' if hasher_info['salt_used'] else 'いいえ'}")
    print(f"🔄 反復回数: {hasher_info['iterations']:,}回")
    print(f"📋 説明: {hasher_info['description']}")
    print()
    
    # テストケース（デモ用に短縮）
    test_cases = [
        ("a", 1, string.ascii_lowercase),
        ("ab", 2, string.ascii_lowercase),
    ]
    
    success_count = 0
    total_time = 0
    total_attempts = 0
    
    for i, (test_password, max_length, charset) in enumerate(test_cases, 1):
        print(f"🧪 テストケース {i}: '{test_password}' (最大{max_length}文字)")
        
        # パスワードをハッシュ化
        target_hash = CurrentHasher.hash(test_password)
        
        # ブルートフォース攻撃を実行（30秒タイムアウト）
        found_password, attempts, elapsed = brute_force_attack(target_hash, max_length, charset, timeout=30)
        
        if found_password:
            success_count += 1
            total_time += elapsed
            total_attempts += attempts
            print(f"✅ 成功: '{found_password}' (期待値: '{test_password}')")
        else:
            print(f"❌ 失敗: パスワードが見つかりませんでした")
        
        print("-" * 40)
    
    # 結果サマリー
    print(f"\n📊 ブルートフォース攻撃結果サマリー")
    print(f"=" * 40)
    print(f"🎯 成功したテストケース: {success_count}/{len(test_cases)}")
    print(f"⏱️  総所要時間: {total_time:.3f}秒")
    print(f"🔢 総試行回数: {total_attempts:,}回")
    print(f"📈 平均クラッキング時間: {total_time/success_count:.3f}秒" if success_count > 0 else "📈 平均クラッキング時間: N/A")
    print(f"⚡ 平均試行回数: {total_attempts/success_count:,.0f}回" if success_count > 0 else "⚡ 平均試行回数: N/A")
    
    if success_count > 0:
        print(f"\n⚠️  脆弱性が確認されました！")
        print(f"🔴 ブルートフォース攻撃により {success_count} 個のパスワードがクラックされました")
        print(f"🔴 平均 {total_time/success_count:.3f} 秒でパスワードが破られました")
    else:
        print(f"\n✅ ブルートフォース攻撃に対して耐性があります")


def demo_complexity_impact():
    """
    文字セットの複雑さが与える影響のデモ
    """
    print(f"\n" + "=" * 60)
    print("🔤 文字セット複雑さの影響デモ")
    print("=" * 60)
    
    test_password = "ab"
    target_hash = CurrentHasher.hash(test_password)
    
    charsets = [
        ("数字のみ", string.digits, "0123456789"),
        ("小文字のみ", string.ascii_lowercase, "abcdefghijklmnopqrstuvwxyz"),
    ]
    
    print(f"🎯 テストパスワード: '{test_password}'")
    print()
    
    for charset_name, charset, charset_desc in charsets:
        print(f"🔤 {charset_name}: {charset_desc}")
        
        # 組み合わせ数を計算
        total_combinations = sum(len(charset) ** i for i in range(1, 3))  # 1-2文字
        print(f"📊 総組み合わせ数: {total_combinations:,}")
        
        # ブルートフォース攻撃を実行（30秒タイムアウト）
        found_password, attempts, elapsed = brute_force_attack(target_hash, 2, charset, timeout=30)
        
        if found_password:
            print(f"✅ 成功: '{found_password}' - {elapsed:.3f}秒")
        else:
            print(f"❌ 失敗 - {elapsed:.3f}秒")
        
        print("-" * 30)


if __name__ == "__main__":
    print("🚨 OWASP A02:2021 - ブルートフォース攻撃デモ")
    print("⚠️  このデモは教育目的のみです")
    print()
    
    demo_brute_force_attack()
    demo_complexity_impact()
    
    print(f"\n" + "=" * 60)
    print("📚 学習ポイント")
    print("=" * 60)
    print("1. 脆弱なハッシュ化はブルートフォース攻撃に弱い")
    print("2. 短いパスワードは瞬時にクラックされる")
    print("3. 文字セットが複雑になると攻撃時間が増加する")
    print("4. 高速すぎるハッシュ化は攻撃を容易にする")
    print("5. 適切なパスワードハッシュ化は攻撃を困難にする")
