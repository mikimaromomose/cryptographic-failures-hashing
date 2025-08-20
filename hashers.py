#!/usr/bin/env python3
"""
パスワードハッシャーモジュール

このモジュールは脆弱なハッシュ化とセキュアなハッシュ化を提供します。
mainブランチでは脆弱なハッシャー、secure-versionブランチではセキュアなハッシャーを使用します。
"""

import hashlib
import os
import time
from typing import Optional


class WeakHasher:
    """
    脆弱なパスワードハッシャー（OWASP A02:2021 デモ用）
    
    このハッシャーは以下の脆弱性を持っています：
    1. SHA-1は暗号学的に破られている
    2. ソルトを使用していない
    3. 反復回数が1回のみ
    4. 高速すぎる（ブルートフォース攻撃に弱い）
    
    注意: このハッシャーは教育目的のみです。本番環境では絶対に使用しないでください。
    """
    
    @staticmethod
    def hash(password: str) -> str:
        """
        パスワードをSHA-1でハッシュ化（ソルトなし、反復なし）
        """
        return hashlib.sha1(password.encode('utf-8')).hexdigest()
    
    @staticmethod
    def verify(password: str, hash_value: str) -> bool:
        """
        パスワードを検証
        """
        return WeakHasher.hash(password) == hash_value
    
    @staticmethod
    def get_info() -> dict:
        """
        ハッシャーの情報を取得
        """
        return {
            'name': 'Weak SHA-1',
            'algorithm': 'SHA-1',
            'salt_used': False,
            'iterations': 1,
            'description': '脆弱なハッシャー（ソルトなし、反復なし）'
        }


class SecurePBKDF2Hasher:
    """
    セキュアなPBKDF2パスワードハッシャー（OWASP A02:2021 対策版）
    
    このハッシャーは以下のセキュリティ機能を提供します：
    1. PBKDF2アルゴリズム（暗号学的に安全）
    2. 自動生成されるソルト（各パスワードに固有）
    3. 適切な反復回数（100,000回）
    4. 意図的に遅いハッシュ化（ブルートフォース攻撃に強い）
    
    注意: このハッシャーはsecure-versionブランチで使用されます。
    """
    
    @staticmethod
    def hash(password: str) -> str:
        """
        パスワードをPBKDF2でハッシュ化（セキュア）
        """
        salt = os.urandom(16).hex()
        hash_value = hashlib.pbkdf2_hmac(
            'sha256',
            password.encode('utf-8'),
            salt.encode('utf-8'),
            100000  # 10万回の反復
        )
        return f"pbkdf2$100000${salt}${hash_value.hex()}"
    
    @staticmethod
    def verify(password: str, hash_value: str) -> bool:
        """
        パスワードを検証
        """
        try:
            algorithm, iterations, salt, stored_hash = hash_value.split('$')
            iterations = int(iterations)
            
            test_hash = hashlib.pbkdf2_hmac(
                'sha256',
                password.encode('utf-8'),
                salt.encode('utf-8'),
                iterations
            )
            
            return test_hash.hex() == stored_hash
        except:
            return False
    
    @staticmethod
    def get_info() -> dict:
        """
        ハッシャーの情報を取得
        """
        return {
            'name': 'Secure PBKDF2',
            'algorithm': 'PBKDF2-SHA256',
            'salt_used': True,
            'iterations': 100000,
            'description': 'セキュアなPBKDF2ハッシャー（ソルトあり、10万回反復）'
        }


class SecureBCryptHasher:
    """
    セキュアなbcryptパスワードハッシャー（OWASP A02:2021 対策版）
    
    このハッシャーは以下のセキュリティ機能を提供します：
    1. bcryptアルゴリズム（暗号学的に安全）
    2. 自動生成されるソルト（各パスワードに固有）
    3. 適切なコストファクター（12回の反復）
    4. 意図的に遅いハッシュ化（ブルートフォース攻撃に強い）
    
    注意: このハッシャーはsecure-versionブランチで使用されます。
    """
    
    @staticmethod
    def hash(password: str) -> str:
        """
        パスワードをbcryptでハッシュ化（セキュア）
        """
        try:
            import bcrypt
            salt = bcrypt.gensalt(rounds=12)
            hash_value = bcrypt.hashpw(password.encode('utf-8'), salt)
            return hash_value.decode('utf-8')
        except ImportError:
            # bcryptが利用できない場合はPBKDF2にフォールバック
            return SecurePBKDF2Hasher.hash(password)
    
    @staticmethod
    def verify(password: str, hash_value: str) -> bool:
        """
        パスワードを検証
        """
        try:
            import bcrypt
            return bcrypt.checkpw(password.encode('utf-8'), hash_value.encode('utf-8'))
        except ImportError:
            # bcryptが利用できない場合はPBKDF2にフォールバック
            return SecurePBKDF2Hasher.verify(password, hash_value)
    
    @staticmethod
    def get_info() -> dict:
        """
        ハッシャーの情報を取得
        """
        return {
            'name': 'Secure bcrypt',
            'algorithm': 'bcrypt',
            'salt_used': True,
            'iterations': 4096,  # 2^12
            'description': 'セキュアなbcryptハッシャー（ソルトあり、コストファクター12）'
        }


# 現在のブランチに応じてハッシャーを選択
# mainブランチでは脆弱なハッシャー、secure-versionブランチではセキュアなハッシャーを使用
CurrentHasher = SecureBCryptHasher
