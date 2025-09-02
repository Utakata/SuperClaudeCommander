"""
SuperClaude Framework GUI v4.0.8
公式GitHub仕様準拠 - 完全なコマンド生成システム

✅ 22個のスラッシュコマンド (/sc:brainstorm, /sc:implement 等)
✅ 14個の専門AIエージェント (@agent-system-architect 等)
✅ 6つの動作モード (--brainstorm, --introspect 等)
✅ 6つのMCPサーバー統合 (Context7, Sequential, Magic 等)
✅ Windows/Unix互換性
"""

import streamlit as st
import os
from pathlib import Path
from datetime import datetime

# コンポーネントのインポート
from components.command_builder import CommandBuilder
from components.history_manager import HistoryManager
from components.output_display import OutputDisplay
from components.session_manager import SessionManager
from components.mcp_server_manager import MCPServerManager
from utils.command_executor import CommandExecutor
from config.superclaude_config import (
    FRAMEWORK_STATS,
    SYSTEM_CONFIG,
    AGENTS,
    BEHAVIORAL_MODES,
    COMMAND_CATEGORIES,
    SUPERCLAUDE_COMMANDS
)

# ページ設定
st.set_page_config(
    page_title="SuperClaude Framework v4.0.8 - コマンドジェネレーター",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# カスタムCSS
st.markdown("""
<style>
    .stats-container {
        background: linear-gradient(135deg, #2ECC71 0%, #3498DB 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        margin-bottom: 1rem;
    }
    .feature-card {
        background: #F8F9FA;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #2ECC71;
        margin-bottom: 0.5rem;
    }
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(90deg, #2ECC71 0%, #3498DB 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
</style>
""", unsafe_allow_html=True)

# セッション状態の初期化
def initialize_session_state():
    """セッション状態の初期化"""
    if 'command_history' not in st.session_state:
        st.session_state.command_history = []
    
    if 'current_directory' not in st.session_state:
        st.session_state.current_directory = str(Path.cwd())
    
    if 'execution_output' not in st.session_state:
        st.session_state.execution_output = ""
    
    if 'is_executing' not in st.session_state:
        st.session_state.is_executing = False
    
    if 'default_agent' not in st.session_state:
        st.session_state.default_agent = 'senior-developer'
    
    if 'default_mode' not in st.session_state:
        st.session_state.default_mode = 'focused'
    
    if 'session_start_time' not in st.session_state:
        st.session_state.session_start_time = datetime.now()

initialize_session_state()

# コマンド実行関数
def execute_command(command):
    """コマンドを実行し、結果を保存"""
    st.session_state.is_executing = True
    
    executor = CommandExecutor()
    success, output = executor.execute_command(
        command, 
        st.session_state.current_directory
    )
    
    st.session_state.execution_output = output
    st.session_state.is_executing = False
    
    # 履歴に追加
    history_entry = {
        "command": command,
        "directory": st.session_state.current_directory,
        "output": output,
        "success": success,
        "timestamp": executor.get_current_timestamp()
    }
    st.session_state.command_history.append(history_entry)
    
    # 最大履歴数を超えた場合は古いものを削除
    if len(st.session_state.command_history) > SYSTEM_CONFIG['max_history']:
        st.session_state.command_history = st.session_state.command_history[-SYSTEM_CONFIG['max_history']:]
    
    st.rerun()

# メインヘッダー
st.markdown('<h1 class="main-header">🚀 SuperClaude Framework v4.0.8</h1>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; color: #666;">公式GitHub仕様準拠 - 完全なコマンド生成システム</p>', unsafe_allow_html=True)

# フレームワーク統計の表示
with st.container():
    st.markdown('<div class="stats-container">', unsafe_allow_html=True)
    col1, col2, col3, col4, col5, col6 = st.columns(6)
    
    with col1:
        st.metric("🎯 コマンド", FRAMEWORK_STATS['total_commands'])
    with col2:
        st.metric("🤖 エージェント", FRAMEWORK_STATS['total_agents'])
    with col3:
        st.metric("🎨 モード", FRAMEWORK_STATS['total_modes'])
    with col4:
        st.metric("🔌 MCPサーバー", FRAMEWORK_STATS['total_mcp_servers'])
    with col5:
        st.metric("🚩 フラグ", FRAMEWORK_STATS['total_flags'])
    with col6:
        st.metric("📦 バージョン", FRAMEWORK_STATS['version'])
    
    st.markdown('</div>', unsafe_allow_html=True)

# タブインターフェース
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🚀 コマンドジェネレーター",
    "🎯 コマンド実行",
    "📚 履歴管理", 
    "💼 セッション管理",
    "📊 統計情報"
])

# サイドバー - コマンドビルダー
with st.sidebar:
    st.header("📝 コマンドビルダー")
    
    # クイックアクセス機能
    with st.expander("⚡ クイックアクセス", expanded=False):
        st.subheader("よく使う機能")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🔧 コード生成", use_container_width=True):
                st.session_state.quick_command = "/code"
                st.rerun()
            if st.button("📊 分析実行", use_container_width=True):
                st.session_state.quick_command = "/analyze"
                st.rerun()
            if st.button("🔒 セキュリティ監査", use_container_width=True):
                st.session_state.quick_command = "/security"
                st.rerun()
        
        with col2:
            if st.button("📝 ドキュメント生成", use_container_width=True):
                st.session_state.quick_command = "/document"
                st.rerun()
            if st.button("✅ テスト作成", use_container_width=True):
                st.session_state.quick_command = "/test"
                st.rerun()
            if st.button("🚀 デプロイ設定", use_container_width=True):
                st.session_state.quick_command = "/deploy"
                st.rerun()
    
    st.divider()
    
    # プロジェクトコンテキスト管理
    st.subheader("📁 プロジェクトコンテキスト")
    
    # 現在のディレクトリ表示
    current_dir_display = st.text_input(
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
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("📂 変更", use_container_width=True):
            if new_directory and os.path.exists(new_directory):
                st.session_state.current_directory = new_directory
                st.success("変更完了")
                st.rerun()
            elif new_directory:
                st.error("ディレクトリが存在しません")
    
    with col2:
        if st.button("🏠 ホームに戻る", use_container_width=True):
            st.session_state.current_directory = str(Path.home())
            st.rerun()
    
    st.divider()
    
    # コマンドビルダーコンポーネント
    command_builder = CommandBuilder()
    built_command = command_builder.render()
    
    # コマンド実行ボタン
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🚀 実行", 
                     disabled=st.session_state.is_executing or not built_command,
                     use_container_width=True,
                     type="primary"):
            if built_command:
                execute_command(built_command)
    
    with col2:
        if st.button("🧪 テスト実行",
                     disabled=st.session_state.is_executing or not built_command,
                     use_container_width=True):
            if built_command:
                st.info(f"テストモード: {built_command}")

# タブ1: コマンドジェネレーター (メイン機能)
with tab1:
    # MCPサーバーマネージャーを表示（コマンドジェネレーター統合）
    mcp_manager = MCPServerManager()
    mcp_manager.render()

# タブ2: コマンド実行
with tab2:
    # 出力表示コンポーネント
    output_display = OutputDisplay()
    output_display.render(st.session_state.execution_output, st.session_state.is_executing)
    
    # 実行統計
    if st.session_state.command_history:
        st.divider()
        col1, col2, col3, col4 = st.columns(4)
        
        total_commands = len(st.session_state.command_history)
        successful_commands = sum(1 for cmd in st.session_state.command_history if cmd['success'])
        
        with col1:
            st.metric("総実行数", total_commands)
        with col2:
            st.metric("成功", successful_commands)
        with col3:
            st.metric("失敗", total_commands - successful_commands)
        with col4:
            success_rate = (successful_commands / total_commands * 100) if total_commands > 0 else 0
            st.metric("成功率", f"{success_rate:.1f}%")

# タブ3: 履歴管理
with tab3:
    history_manager = HistoryManager()
    selected_command = history_manager.render(st.session_state.command_history)
    
    if selected_command:
        st.divider()
        st.subheader("📋 選択されたコマンドの操作")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("🔄 再実行", key="history_rerun", use_container_width=True):
                execute_command(selected_command['command'])
        
        with col2:
            if st.button("📝 編集して実行", key="history_edit", use_container_width=True):
                st.session_state.edit_command = selected_command['command']
                st.info("コマンドビルダーで編集してください")
        
        with col3:
            if st.button("📋 クリップボードにコピー", key="history_copy", use_container_width=True):
                st.code(selected_command['command'])
                st.success("コマンドを表示しました（手動でコピーしてください）")

# タブ4: セッション管理
with tab4:
    session_manager = SessionManager()
    session_manager.render()

# タブ5: 統計情報
with tab5:
    st.header("📊 システム統計とインサイト")
    
    # システム情報
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🖥️ システム情報")
        st.markdown(f"""
        <div class="feature-card">
        <b>フレームワーク:</b> {SYSTEM_CONFIG['framework_name']}<br>
        <b>バージョン:</b> {SYSTEM_CONFIG['version']}<br>
        <b>プラットフォーム:</b> {'Windows/Unix対応' if SYSTEM_CONFIG['windows_support'] else 'Unix'}<br>
        <b>デフォルトタイムアウト:</b> {SYSTEM_CONFIG['timeout']}秒<br>
        <b>最大履歴保存数:</b> {SYSTEM_CONFIG['max_history']}
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.subheader("🎯 現在の設定")
        st.markdown(f"""
        <div class="feature-card">
        <b>デフォルトエージェント:</b> {AGENTS[st.session_state.default_agent]['name']}<br>
        <b>デフォルトモード:</b> {BEHAVIORAL_MODES[st.session_state.default_mode]['name']}<br>
        <b>Temperature:</b> {SYSTEM_CONFIG['default_temperature']}<br>
        <b>Max Tokens:</b> {SYSTEM_CONFIG['default_max_tokens']}<br>
        <b>自動保存:</b> {'有効' if SYSTEM_CONFIG['auto_save_history'] else '無効'}
        </div>
        """, unsafe_allow_html=True)
    
    # コマンドカテゴリー統計
    st.divider()
    st.subheader("📂 コマンドカテゴリー")
    
    category_counts = {}
    for cmd_info in SUPERCLAUDE_COMMANDS.values():
        category = cmd_info['category']
        category_counts[category] = category_counts.get(category, 0) + 1
    
    cols = st.columns(4)
    for i, (category, count) in enumerate(category_counts.items()):
        with cols[i % 4]:
            icon, name = COMMAND_CATEGORIES.get(category, ["📁", category])
            st.metric(f"{icon} {name}", count)
    
    # 使用頻度の高いコマンド
    if st.session_state.command_history:
        st.divider()
        st.subheader("🏆 使用頻度の高いコマンド")
        
        command_freq = {}
        for cmd in st.session_state.command_history:
            base_cmd = cmd['command'].split()[1] if len(cmd['command'].split()) > 1 else cmd['command']
            command_freq[base_cmd] = command_freq.get(base_cmd, 0) + 1
        
        sorted_commands = sorted(command_freq.items(), key=lambda x: x[1], reverse=True)[:5]
        
        for cmd, count in sorted_commands:
            st.markdown(f"**{cmd}**: {count}回使用")

# フッター
st.divider()
st.markdown("""
<div style='text-align: center; color: #666; padding: 2rem 0;'>
    <small>
    <b>SuperClaude GUI Framework v4.0.8</b><br>
    高度なメタプログラミング設定フレームワーク<br>
    22コマンド | 14エージェント | 6モード | 6MCPサーバー<br>
    <a href="https://github.com/SuperClaude-Org/SuperClaude_Framework" target="_blank">GitHub</a> | 
    <a href="https://superclaude.netlify.app/" target="_blank">Documentation</a>
    </small>
</div>
""", unsafe_allow_html=True)

# Windows互換性の確保
if os.name == 'nt':  # Windows
    # Windowsパス処理の最適化
    import subprocess
    subprocess.run = lambda *args, **kwargs: subprocess.run(*args, shell=True, **kwargs)