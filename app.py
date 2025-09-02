import streamlit as st
import os
import json
from pathlib import Path
from components.command_builder import CommandBuilder
from components.history_manager import HistoryManager
from components.output_display import OutputDisplay
from utils.command_executor import CommandExecutor
from config.supercloud_config import SUPERCLOUD_COMMANDS, PERSONAS

# ページ設定
st.set_page_config(
    page_title="SuperClaude GUI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# セッション状態の初期化
if 'command_history' not in st.session_state:
    st.session_state.command_history = []

if 'current_directory' not in st.session_state:
    st.session_state.current_directory = str(Path.cwd())

if 'execution_output' not in st.session_state:
    st.session_state.execution_output = ""

if 'is_executing' not in st.session_state:
    st.session_state.is_executing = False

# メインタイトル
st.title("🤖 SuperClaude GUI インターフェース")
st.markdown("SuperClaude CLIツール用の直感的なグラフィカルインターフェース")

# サイドバー - コマンドビルダー
with st.sidebar:
    st.header("📝 コマンドビルダー")
    
    # プロジェクトコンテキスト管理
    st.subheader("📁 プロジェクトコンテキスト")
    
    # 現在のディレクトリ表示
    st.text_input(
        "現在の作業ディレクトリ",
        value=st.session_state.current_directory,
        key="current_dir_display",
        disabled=True
    )
    
    # ディレクトリ変更
    new_directory = st.text_input(
        "新しいディレクトリパス",
        placeholder="例: /path/to/project"
    )
    
    if st.button("📂 ディレクトリ変更"):
        if new_directory and os.path.exists(new_directory):
            st.session_state.current_directory = new_directory
            st.success(f"ディレクトリを変更しました: {new_directory}")
            st.rerun()
        elif new_directory:
            st.error("指定されたディレクトリが存在しません")
    
    st.divider()
    
    # コマンドビルダーコンポーネント
    command_builder = CommandBuilder()
    built_command = command_builder.render()
    
    # コマンド実行ボタン
    if st.button("🚀 コマンド実行", 
                 disabled=st.session_state.is_executing or not built_command):
        if built_command:
            # 実行状態を設定
            st.session_state.is_executing = True
            
            # コマンド実行
            executor = CommandExecutor()
            success, output = executor.execute_command(
                built_command, 
                st.session_state.current_directory
            )
            
            # 結果をセッション状態に保存
            st.session_state.execution_output = output
            st.session_state.is_executing = False
            
            # 履歴に追加
            history_entry = {
                "command": built_command,
                "directory": st.session_state.current_directory,
                "output": output,
                "success": success,
                "timestamp": executor.get_current_timestamp()
            }
            st.session_state.command_history.append(history_entry)
            
            # 画面を更新
            st.rerun()

# メインコンテンツエリア
col1, col2 = st.columns([2, 1])

with col1:
    # 出力表示コンポーネント
    output_display = OutputDisplay()
    output_display.render(st.session_state.execution_output, st.session_state.is_executing)

with col2:
    # 履歴管理コンポーネント
    history_manager = HistoryManager()
    selected_command = history_manager.render(st.session_state.command_history)
    
    # 履歴から選択されたコマンドの処理
    if selected_command:
        # 選択されたコマンドの詳細を表示
        st.subheader("📋 選択されたコマンド")
        st.code(selected_command['command'], language='bash')
        
        col_rerun, col_edit = st.columns(2)
        
        with col_rerun:
            if st.button("🔄 再実行", key=f"rerun_{selected_command['timestamp']}"):
                st.session_state.is_executing = True
                
                executor = CommandExecutor()
                success, output = executor.execute_command(
                    selected_command['command'],
                    selected_command['directory']
                )
                
                st.session_state.execution_output = output
                st.session_state.is_executing = False
                
                # 新しい履歴エントリとして追加
                new_entry = {
                    "command": selected_command['command'],
                    "directory": selected_command['directory'],
                    "output": output,
                    "success": success,
                    "timestamp": executor.get_current_timestamp()
                }
                st.session_state.command_history.append(new_entry)
                st.rerun()
        
        with col_edit:
            if st.button("✏️ 編集", key=f"edit_{selected_command['timestamp']}"):
                st.info("編集機能は今後のバージョンで実装予定です")

# フッター
st.divider()
st.markdown("""
<div style='text-align: center; color: #666;'>
    <small>SuperClaude GUI v1.0 | 高度なAI駆動開発ツール</small>
</div>
""", unsafe_allow_html=True)
