import subprocess
import os
import threading
import queue
from datetime import datetime
import streamlit as st

class CommandExecutor:
    """SuperClaudeコマンドの実行を管理するユーティリティ"""
    
    def __init__(self):
        self.timeout = 300  # 5分のタイムアウト
    
    def execute_command(self, command, working_directory):
        """
        指定されたコマンドを実行し、結果を返す
        
        Args:
            command (str): 実行するコマンド
            working_directory (str): 作業ディレクトリ
        
        Returns:
            tuple: (success: bool, output: str)
        """
        try:
            # 作業ディレクトリの存在確認
            if not os.path.exists(working_directory):
                return False, f"エラー: 作業ディレクトリが存在しません: {working_directory}"
            
            # 環境変数の設定（必要に応じて）
            env = os.environ.copy()
            
            # Subprocessでコマンドを実行
            process = subprocess.Popen(
                command,
                shell=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                cwd=working_directory,
                env=env,
                text=True,
                bufsize=1,
                universal_newlines=True
            )
            
            # タイムアウト付きでプロセスを待機
            try:
                output, _ = process.communicate(timeout=self.timeout)
                return_code = process.returncode
                
                if return_code == 0:
                    return True, output
                else:
                    return False, f"コマンドが失敗しました (終了コード: {return_code})\n\n{output}"
            
            except subprocess.TimeoutExpired:
                process.kill()
                return False, f"コマンドがタイムアウトしました ({self.timeout}秒)"
        
        except FileNotFoundError:
            return False, "エラー: SuperClaudeコマンドが見つかりません。SuperClaudeがインストールされているか確認してください。"
        
        except PermissionError:
            return False, "エラー: コマンドの実行権限がありません。"
        
        except Exception as e:
            return False, f"予期しないエラーが発生しました: {str(e)}"
    
    def execute_command_async(self, command, working_directory, callback):
        """
        非同期でコマンドを実行する（将来の拡張用）
        
        Args:
            command (str): 実行するコマンド
            working_directory (str): 作業ディレクトリ
            callback (function): 完了時に呼び出される関数
        """
        def run():
            success, output = self.execute_command(command, working_directory)
            callback(success, output)
        
        thread = threading.Thread(target=run)
        thread.start()
        return thread
    
    def validate_command(self, command):
        """
        コマンドの基本的な検証を行う
        
        Args:
            command (str): 検証するコマンド
        
        Returns:
            tuple: (is_valid: bool, message: str)
        """
        if not command.strip():
            return False, "コマンドが空です"
        
        if not command.startswith('claude'):
            return False, "SuperClaudeコマンドはclaudeで始まる必要があります"
        
        # 危険なコマンドのチェック
        dangerous_patterns = ['rm -rf', 'del /f', 'format', 'mkfs']
        for pattern in dangerous_patterns:
            if pattern in command.lower():
                return False, f"危険なコマンドパターンが検出されました: {pattern}"
        
        return True, "コマンドは有効です"
    
    def get_current_timestamp(self):
        """現在のタイムスタンプを取得"""
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def check_superclaud_installation(self):
        """
        SuperClaudeの インストール状況を確認
        
        Returns:
            tuple: (is_installed: bool, version: str)
        """
        try:
            result = subprocess.run(
                ['claude', '--version'],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if result.returncode == 0:
                version = result.stdout.strip()
                return True, version
            else:
                return False, "バージョン情報を取得できませんでした"
        
        except FileNotFoundError:
            return False, "SuperClaudeがインストールされていません"
        
        except subprocess.TimeoutExpired:
            return False, "バージョンチェックがタイムアウトしました"
        
        except Exception as e:
            return False, f"エラー: {str(e)}"
