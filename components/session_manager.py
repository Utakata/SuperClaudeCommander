"""セッション管理コンポーネント"""

import streamlit as st
import json
import yaml
from datetime import datetime
from pathlib import Path
import os

class SessionManager:
    """コマンド履歴とセッション状態の保存・復元を管理"""
    
    def __init__(self):
        self.session_dir = Path("./sessions")
        self.ensure_session_directory()
    
    def ensure_session_directory(self):
        """セッションディレクトリの作成"""
        self.session_dir.mkdir(exist_ok=True)
    
    def render(self):
        """セッション管理UIをレンダリング"""
        st.header("💼 セッション管理")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # セッション保存
            st.subheader("📥 セッションを保存")
            
            session_name = st.text_input(
                "セッション名",
                value=f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
                key="session_save_name"
            )
            
            export_format = st.selectbox(
                "エクスポート形式",
                ["JSON", "YAML", "Markdown"],
                key="session_export_format"
            )
            
            if st.button("💾 現在のセッションを保存", key="save_session_btn"):
                success = self.save_session(session_name, export_format.lower())
                if success:
                    st.success(f"セッションを保存しました: {session_name}")
                else:
                    st.error("セッションの保存に失敗しました")
        
        with col2:
            # セッション復元
            st.subheader("📤 セッションを復元")
            
            saved_sessions = self.get_saved_sessions()
            
            if saved_sessions:
                selected_session = st.selectbox(
                    "保存済みセッション",
                    saved_sessions,
                    key="session_restore_select"
                )
                
                if st.button("🔄 セッションを復元", key="restore_session_btn"):
                    success = self.restore_session(selected_session)
                    if success:
                        st.success(f"セッションを復元しました: {selected_session}")
                        st.rerun()
                    else:
                        st.error("セッションの復元に失敗しました")
            else:
                st.info("保存済みセッションがありません")
        
        # セッション統計
        st.divider()
        st.subheader("📊 セッション統計")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                "実行コマンド数",
                len(st.session_state.get('command_history', []))
            )
        
        with col2:
            st.metric(
                "現在の作業ディレクトリ",
                Path(st.session_state.get('current_directory', '.')).name
            )
        
        with col3:
            st.metric(
                "保存済みセッション",
                len(saved_sessions)
            )
        
        with col4:
            if 'session_start_time' in st.session_state:
                duration = datetime.now() - st.session_state.session_start_time
                st.metric(
                    "セッション時間",
                    f"{duration.seconds // 60}分"
                )
    
    def save_session(self, name, format="json"):
        """セッションを保存"""
        try:
            session_data = {
                "name": name,
                "timestamp": datetime.now().isoformat(),
                "command_history": st.session_state.get('command_history', []),
                "current_directory": st.session_state.get('current_directory', './'),
                "settings": {
                    "default_agent": st.session_state.get('default_agent', 'senior-developer'),
                    "default_mode": st.session_state.get('default_mode', 'focused')
                }
            }
            
            file_path = self.session_dir / f"{name}.{format}"
            
            if format == "json":
                with open(file_path, 'w', encoding='utf-8') as f:
                    json.dump(session_data, f, ensure_ascii=False, indent=2)
            elif format == "yaml":
                with open(file_path, 'w', encoding='utf-8') as f:
                    yaml.dump(session_data, f, allow_unicode=True)
            elif format == "markdown":
                self.save_as_markdown(session_data, file_path)
            
            return True
        except Exception as e:
            st.error(f"セッション保存エラー: {str(e)}")
            return False
    
    def save_as_markdown(self, session_data, file_path):
        """マークダウン形式で保存"""
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(f"# SuperClaude Session: {session_data['name']}\n\n")
            f.write(f"**Date:** {session_data['timestamp']}\n\n")
            f.write(f"**Working Directory:** `{session_data['current_directory']}`\n\n")
            
            f.write("## Command History\n\n")
            for i, cmd in enumerate(session_data['command_history'], 1):
                f.write(f"### Command {i}\n")
                f.write(f"**Command:** `{cmd['command']}`\n")
                f.write(f"**Time:** {cmd['timestamp']}\n")
                f.write(f"**Status:** {'✅ Success' if cmd['success'] else '❌ Failed'}\n\n")
                if cmd.get('output'):
                    f.write("**Output:**\n```\n")
                    f.write(cmd['output'][:500])
                    if len(cmd['output']) > 500:
                        f.write("\n... (truncated)")
                    f.write("\n```\n\n")
    
    def restore_session(self, session_file):
        """セッションを復元"""
        try:
            file_path = self.session_dir / session_file
            
            if file_path.suffix == '.json':
                with open(file_path, 'r', encoding='utf-8') as f:
                    session_data = json.load(f)
            elif file_path.suffix == '.yaml':
                with open(file_path, 'r', encoding='utf-8') as f:
                    session_data = yaml.safe_load(f)
            else:
                return False
            
            # セッション状態を復元
            st.session_state.command_history = session_data['command_history']
            st.session_state.current_directory = session_data['current_directory']
            
            if 'settings' in session_data:
                st.session_state.default_agent = session_data['settings'].get('default_agent')
                st.session_state.default_mode = session_data['settings'].get('default_mode')
            
            return True
        except Exception as e:
            st.error(f"セッション復元エラー: {str(e)}")
            return False
    
    def get_saved_sessions(self):
        """保存済みセッション一覧を取得"""
        sessions = []
        if self.session_dir.exists():
            for file in self.session_dir.iterdir():
                if file.suffix in ['.json', '.yaml']:
                    sessions.append(file.name)
        return sorted(sessions, reverse=True)