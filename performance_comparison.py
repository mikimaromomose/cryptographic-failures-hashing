#!/usr/bin/env python3
"""
パフォーマンス比較デモ（OWASP A02:2021 デモ用）

このスクリプトは脆弱なハッシュ化とセキュアなハッシュ化のパフォーマンスを比較します。
"""

import time
from hashers import CurrentHasher


def measure_hash_performance(iterations: int = 100000) -> dict:
    """
    ハッシュ化のパフォーマンスを測定
    
    Args:
        iterations: 測定回数
    
    Returns:
        パフォーマンス情報の辞書
    """
    test_password = "test123"
    
    print(f"🔬 ハッシュ化パフォーマンスを測定中...")
    print(f"📊 測定回数: {iterations:,}回")
    print(f"🔑 テストパスワード: '{test_password}'")
    print("-" * 50)
    
    start_time = time.time()
    
    for i in range(iterations):
        CurrentHasher.hash(test_password)
        
        # 進捗表示（10%ごと）
        if (i + 1) % (iterations // 10) == 0:
            progress = (i + 1) / iterations * 100
            elapsed = time.time() - start_time
            rate = (i + 1) / elapsed if elapsed > 0 else 0
            print(f"進捗: {progress:.0f}% - 速度: {rate:,.0f} ハッシュ/秒")
    
    elapsed = time.time() - start_time
    rate = iterations / elapsed
    
    return {
        'iterations': iterations,
        'elapsed_time': elapsed,
        'hash_rate': rate,
        'time_per_hash': elapsed / iterations
    }


def demo_performance_comparison():
    """
    パフォーマンス比較デモのメイン関数
    """
    print("=" * 60)
    print("⚡ パフォーマンス比較デモ")
    print("=" * 60)
    
    # ハッシャー情報を表示
    hasher_info = CurrentHasher.get_info()
    print(f"🔧 使用ハッシャー: {hasher_info['name']}")
    print(f"📝 アルゴリズム: {hasher_info['algorithm']}")
    print(f"🧂 ソルト使用: {'はい' if hasher_info['salt_used'] else 'いいえ'}")
    print(f"🔄 反復回数: {hasher_info['iterations']:,}回")
    print(f"📋 説明: {hasher_info['description']}")
    print()
    
    # パフォーマンス測定（デモ用に短縮）
    iterations = 10
    performance = measure_hash_performance(iterations)
    
    print(f"\n📊 パフォーマンス測定結果")
    print(f"=" * 40)
    print(f"🔢 測定回数: {performance['iterations']:,}回")
    print(f"⏱️  所要時間: {performance['elapsed_time']:.3f}秒")
    print(f"⚡ ハッシュ化速度: {performance['hash_rate']:,.0f} ハッシュ/秒")
    print(f"📈 1ハッシュあたりの時間: {performance['time_per_hash']*1000:.3f}ミリ秒")
    
    # 100万回のハッシュ化に要する時間を計算
    million_time = 1000000 / performance['hash_rate']
    print(f"🔢 100万回のハッシュ化に要する時間: {million_time:.2f}秒")
    
    # 脆弱性の評価
    print(f"\n⚠️  脆弱性評価")
    print(f"=" * 40)
    
    if performance['hash_rate'] > 1000000:  # 100万ハッシュ/秒以上
        print(f"🔴 非常に高速 - ブルートフォース攻撃に極めて弱い")
        print(f"🔴 1秒間に {performance['hash_rate']:,.0f} 回のハッシュ化が可能")
        print(f"🔴 短いパスワードは瞬時にクラックされる")
    elif performance['hash_rate'] > 100000:  # 10万ハッシュ/秒以上
        print(f"🟡 高速 - ブルートフォース攻撃に弱い")
        print(f"🟡 1秒間に {performance['hash_rate']:,.0f} 回のハッシュ化が可能")
        print(f"🟡 短いパスワードは数秒でクラックされる")
    elif performance['hash_rate'] > 1000:  # 1000ハッシュ/秒以上
        print(f"🟠 中程度 - ブルートフォース攻撃にやや弱い")
        print(f"🟠 1秒間に {performance['hash_rate']:,.0f} 回のハッシュ化が可能")
        print(f"🟠 短いパスワードは数分でクラックされる")
    else:
        print(f"🟢 低速 - ブルートフォース攻撃に強い")
        print(f"🟢 1秒間に {performance['hash_rate']:.0f} 回のハッシュ化が可能")
        print(f"🟢 ブルートフォース攻撃が現実的でない")


def demo_brute_force_time_estimation():
    """
    ブルートフォース攻撃時間の推定デモ
    """
    print(f"\n" + "=" * 60)
    print("⏰ ブルートフォース攻撃時間推定")
    print("=" * 60)
    
    # パフォーマンス測定（デモ用に短縮）
    hasher_info = CurrentHasher.get_info()
    iterations = 10
    performance = measure_hash_performance(iterations)  # 短時間で測定
    hash_rate = performance['hash_rate']
    
    print(f"⚡ 現在のハッシュ化速度: {hash_rate:,.0f} ハッシュ/秒")
    print()
    
    # 異なる文字セットと長さでの攻撃時間を推定
    scenarios = [
        ("数字のみ (0-9)", 10, "4桁", 10**4),
        ("数字のみ (0-9)", 10, "6桁", 10**6),
        ("数字のみ (0-9)", 10, "8桁", 10**8),
        ("小文字のみ (a-z)", 26, "4桁", 26**4),
        ("小文字のみ (a-z)", 26, "6桁", 26**6),
        ("小文字のみ (a-z)", 26, "8桁", 26**8),
        ("数字+小文字 (0-9, a-z)", 36, "4桁", 36**4),
        ("数字+小文字 (0-9, a-z)", 36, "6桁", 36**6),
        ("数字+小文字+大文字 (0-9, a-z, A-Z)", 62, "4桁", 62**4),
        ("数字+小文字+大文字 (0-9, a-z, A-Z)", 62, "6桁", 62**6),
    ]
    
    print(f"{'文字セット':<25} {'文字数':<8} {'長さ':<8} {'組み合わせ数':<15} {'推定時間':<15}")
    print("-" * 80)
    
    for charset_name, charset_size, length_name, combinations in scenarios:
        estimated_time = combinations / hash_rate
        
        # 時間を読みやすい形式に変換
        if estimated_time < 1:
            time_str = f"{estimated_time*1000:.1f}ミリ秒"
        elif estimated_time < 60:
            time_str = f"{estimated_time:.1f}秒"
        elif estimated_time < 3600:
            time_str = f"{estimated_time/60:.1f}分"
        elif estimated_time < 86400:
            time_str = f"{estimated_time/3600:.1f}時間"
        elif estimated_time < 31536000:
            time_str = f"{estimated_time/86400:.1f}日"
        else:
            time_str = f"{estimated_time/31536000:.1f}年"
        
        print(f"{charset_name:<25} {charset_size:<8} {length_name:<8} {combinations:<15,} {time_str:<15}")


def demo_security_implications():
    """
    セキュリティへの影響デモ
    """
    print(f"\n" + "=" * 60)
    print("🔒 セキュリティへの影響")
    print("=" * 60)
    
    # パフォーマンス測定（デモ用に短縮）
    hasher_info = CurrentHasher.get_info()
    iterations = 10
    performance = measure_hash_performance(iterations)
    hash_rate = performance['hash_rate']
    
    print(f"⚡ 現在のハッシュ化速度: {hash_rate:,.0f} ハッシュ/秒")
    print()
    
    # 実際の攻撃シナリオ
    scenarios = [
        ("辞書攻撃 (10,000語)", 10000, "瞬時"),
        ("短いパスワード (4桁数字)", 10000, "瞬時"),
        ("短いパスワード (6桁数字)", 1000000, "数秒"),
        ("中程度パスワード (8桁数字)", 100000000, "数分"),
        ("複雑パスワード (6桁英数字)", 56800235584, "数時間"),
        ("強力パスワード (8桁英数字)", 218340105584896, "数ヶ月"),
    ]
    
    print(f"{'攻撃シナリオ':<25} {'試行回数':<15} {'推定時間':<10}")
    print("-" * 50)
    
    for scenario, attempts, estimated_time in scenarios:
        actual_time = attempts / hash_rate
        
        if actual_time < 1:
            time_str = "瞬時"
        elif actual_time < 60:
            time_str = f"{actual_time:.1f}秒"
        elif actual_time < 3600:
            time_str = f"{actual_time/60:.1f}分"
        elif actual_time < 86400:
            time_str = f"{actual_time/3600:.1f}時間"
        elif actual_time < 31536000:
            time_str = f"{actual_time/86400:.1f}日"
        else:
            time_str = f"{actual_time/31536000:.1f}年"
        
        print(f"{scenario:<25} {attempts:<15,} {time_str:<10}")


if __name__ == "__main__":
    print("🚨 OWASP A02:2021 - パフォーマンス比較デモ")
    print("⚠️  このデモは教育目的のみです")
    print()
    
    demo_performance_comparison()
    demo_brute_force_time_estimation()
    demo_security_implications()
    
    print(f"\n" + "=" * 60)
    print("📚 学習ポイント")
    print("=" * 60)
    print("1. 高速すぎるハッシュ化はブルートフォース攻撃を容易にする")
    print("2. 適切なパスワードハッシュ化は意図的に遅く設計されている")
    print("3. 反復回数（ストレッチング）により攻撃時間を延長できる")
    print("4. パフォーマンスとセキュリティのトレードオフが重要")
    print("5. 現代的なハッシュ化アルゴリズムは速度を制御する機能を持つ")
