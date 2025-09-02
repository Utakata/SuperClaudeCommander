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

# コンポーネントのインポート
from components.command_generator_wizard import CommandGeneratorWizard
from components.superclaude_command_generator import SuperClaudeCommandGenerator
from config.superclaude_framework_complete import (
    SUPERCLAUDE_COMMANDS,
    SUPERCLAUDE_AGENTS,
    BEHAVIORAL_MODES
)
from config.superclaude_config import (
    FRAMEWORK_STATS,
    SYSTEM_CONFIG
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
    if 'generated_commands' not in st.session_state:
        st.session_state.generated_commands = []
    
    if 'wizard_step' not in st.session_state:
        st.session_state.wizard_step = 1
    
    if 'wizard_config' not in st.session_state:
        st.session_state.wizard_config = {}
    
    if 'command_queue' not in st.session_state:
        st.session_state.command_queue = []
    
    if 'current_command_config' not in st.session_state:
        st.session_state.current_command_config = {}

initialize_session_state()

# ヘッダー
st.markdown("# 🚀 SuperClaude Framework v4.0.8")
st.caption("GitHubリファレンス準拠 - コマンド生成システム")

# タブインターフェース
tab1, tab2, tab3, tab4 = st.tabs([
    "🎯 コマンド生成ウィザード",
    "🔧 詳細設定",
    "📚 履歴",
    "ℹ️ ヘルプ"
])

# サイドバー - クイックアクセス
with st.sidebar:
    st.header("⚡ クイックアクセス")
    
    # フレームワーク統計
    col1, col2 = st.columns(2)
    with col1:
        st.metric("コマンド", "22")
        st.metric("エージェント", "14")
    with col2:
        st.metric("モード", "6")
        st.metric("MCPサーバー", "6")
    
    st.divider()
    
    # よく使うコマンド
    st.subheader("🎯 よく使うコマンド")
    
    quick_commands = {
        "🧠 ブレインストーミング": "/sc:brainstorm",
        "🛠️ 実装": "/sc:implement",
        "🔍 分析": "/sc:analyze",
        "🧪 テスト": "/sc:test",
        "📖 ドキュメント": "/sc:document"
    }
    
    for label, cmd in quick_commands.items():
        if st.button(label, use_container_width=True):
            st.session_state.wizard_config = {'command': cmd}
            st.session_state.wizard_step = 2
            st.rerun()
    
    st.divider()
    
    # リセットボタン
    if st.button("🔄 ウィザードをリセット", use_container_width=True):
        st.session_state.wizard_config = {}
        st.session_state.wizard_step = 1
        st.rerun()

# タブ1: コマンド生成ウィザード (メイン機能)
with tab1:
    wizard = CommandGeneratorWizard()
    wizard.render()

# タブ2: 詳細設定
with tab2:
    generator = SuperClaudeCommandGenerator()
    generator.render()

# タブ3: 履歴
with tab3:
    st.markdown("### 📜 生成履歴")
    
    if 'generated_commands' in st.session_state and st.session_state.generated_commands:
        for i, cmd in enumerate(reversed(st.session_state.generated_commands[-10:])):
            with st.expander(f"コマンド {len(st.session_state.generated_commands) - i}"):
                st.code(cmd, language='bash')
                col1, col2 = st.columns(2)
                with col1:
                    if st.button("📋 コピー用に表示", key=f"copy_{i}", use_container_width=True):
                        st.info("上記のコマンドをコピーしてください")
                with col2:
                    if st.button("🗑️ 削除", key=f"del_{i}", use_container_width=True):
                        st.session_state.generated_commands.pop(-(i+1))
                        st.rerun()
    else:
        st.info("まだコマンドが生成されていません")

# タブ4: ヘルプ
with tab4:
    st.markdown("### 📖 使い方")
    
    with st.expander("🎯 ウィザードモード（推奨）"):
        st.markdown("""
        **ステップバイステップでコマンドを生成：**
        1. **コマンド選択** - 実行したい操作を選択
        2. **引数入力** - 詳細な内容を入力
        3. **オプション設定** - 必要に応じて追加オプション
        4. **エージェント選択** - 専門的なサポートが必要な場合
        5. **確認・生成** - 最終確認してコマンド生成
        """)
    
    with st.expander("🔧 詳細設定モード"):
        st.markdown("""
        **より細かい制御が必要な場合：**
        - すべてのフラグを手動で選択
        - 複数コマンドの組み合わせ
        - テンプレートのカスタマイズ
        """)
    
    with st.expander("📚 コマンド一覧"):
        st.markdown("**主要なコマンド：**")
        for cmd, info in list(SUPERCLAUDE_COMMANDS.items())[:10]:
            st.markdown(f"- `{cmd}` - {info['description']}")
    
    with st.expander("🤖 エージェント一覧"):
        st.markdown("**専門エージェント：**")
        for agent, info in list(SUPERCLAUDE_AGENTS.items())[:10]:
            st.markdown(f"- `{agent}` - {info['description']}")

# フッター
st.divider()
with st.container():
    st.caption("🚀 SuperClaude Framework v4.0.8 - GitHubリファレンス準拠コマンド生成システム")
    st.caption("22コマンド | 14エージェント | 6モード | 6MCPサーバー")