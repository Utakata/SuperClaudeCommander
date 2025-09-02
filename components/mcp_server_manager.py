"""MCPサーバー統合管理コンポーネント"""

import streamlit as st
import os
from config.superclaude_config import MCP_SERVERS
from components.superclaude_command_generator import SuperClaudeCommandGenerator

class MCPServerManager:
    """MCPサーバーの設定と管理"""
    
    def render(self):
        """MCPサーバー管理UIをレンダリング"""
        st.header("🔌 MCP サーバー統合")
        st.markdown("*Model Context Protocol (MCP) サーバーは、Claude Codeの機能を拡張する専門ツールです*")
        
        # 統合状態の概要
        enabled_count = sum(1 for server in MCP_SERVERS.values() if server['config'].get('enabled', False))
        api_required = sum(1 for server in MCP_SERVERS.values() if server['config'].get('api_key_required', False))
        api_configured = sum(1 for server in MCP_SERVERS.values() 
                           if server['config'].get('api_key_required', False) 
                           and os.getenv(server['config'].get('api_key_env', '')))
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("利用可能", len(MCP_SERVERS))
        with col2:
            st.metric("有効", enabled_count)
        with col3:
            st.metric("APIキー必要", f"{api_configured}/{api_required}")
        with col4:
            st.metric("準備完了", f"{(enabled_count/len(MCP_SERVERS)*100):.0f}%")
        
        st.divider()
        
        # タブで整理
        tab1, tab2, tab3 = st.tabs(["📋 サーバー一覧", "⚙️ 設定", "📊 使用パターン"])
        
        with tab1:
            # 各MCPサーバーの詳細
            for server_id, server_info in MCP_SERVERS.items():
                with st.expander(f"{server_info['icon']} **{server_info['name']}** - {server_info['description']}", expanded=False):
                    
                    col1, col2 = st.columns([2, 1])
                    
                    with col1:
                        # サーバー情報
                        st.markdown(f"**🎯 目的:** {server_info.get('purpose', '')}")
                        
                        st.markdown("**✨ 機能:**")
                        for capability in server_info['capabilities']:
                            st.write(f"• {capability}")
                        
                        st.markdown("**🔥 自動起動トリガー:**")
                        for trigger in server_info.get('triggers', []):
                            st.write(f"• {trigger}")
                    
                    with col2:
                        # ステータス表示
                        st.markdown("**📌 要件:**")
                        st.info(server_info.get('requirements', 'なし'))
                        
                        # APIキー状態
                        if server_info['config'].get('api_key_required'):
                            api_env = server_info['config'].get('api_key_env')
                            if os.getenv(api_env):
                                st.success(f"✅ {api_env} 設定済み")
                            else:
                                st.warning(f"⚠️ {api_env} 未設定")
                        else:
                            st.success("✅ APIキー不要")
                        
                        # 有効/無効状態
                        enabled = st.checkbox(
                            "サーバーを有効化",
                            value=server_info['config'].get('enabled', False),
                            key=f"mcp_{server_id}_enabled"
                        )
                        
                        if enabled:
                            server_info['config']['enabled'] = True
                            st.success("有効")
                        else:
                            server_info['config']['enabled'] = False
                            st.info("無効")
        
        with tab2:
            # SuperClaude Framework完全コマンドジェネレーターを使用
            generator = SuperClaudeCommandGenerator()
            generator.render()
            return  # 以降の古いコードをスキップ
            
            st.subheader("⚙️ 設定とコマンド生成")
            
            # 必須APIキー設定のみ表示
            st.markdown("### 必須APIキー設定")
            st.info("以下の2つのサーバーのみAPIキーが必要です（有料サービス）。その他のサーバーはAPIキー不要で利用できます。")
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Magic用APIキー（必須）
                st.markdown("#### ✨ Magic サーバー")
                st.caption("UI生成・コンポーネント作成に必要")
                twentyfirst_key = st.text_input(
                    "TWENTYFIRST_API_KEY",
                    value=os.getenv("TWENTYFIRST_API_KEY", ""),
                    type="password",
                    placeholder="21st.devで取得したAPIキー",
                    help="https://21st.dev でAPIキーを取得"
                )
                if twentyfirst_key:
                    os.environ["TWENTYFIRST_API_KEY"] = twentyfirst_key
                    st.success("✅ 設定済み - Magicサーバー利用可能")
                else:
                    st.warning("⚠️ 未設定 - UI生成機能が制限されます")
                
            with col2:
                # Morphllm用APIキー（必須）
                st.markdown("#### 🔄 Morphllm サーバー")
                st.caption("大規模リファクタリングに必要")
                morph_key = st.text_input(
                    "MORPH_API_KEY",
                    value=os.getenv("MORPH_API_KEY", ""),
                    type="password",
                    placeholder="Morphllmで取得したAPIキー",
                    help="Morphllm APIキーを入力"
                )
                if morph_key:
                    os.environ["MORPH_API_KEY"] = morph_key
                    st.success("✅ 設定済み - Morphllmサーバー利用可能")
                else:
                    st.warning("⚠️ 未設定 - 大規模リファクタリング機能が制限されます")
            
            st.divider()
            
            # APIキー不要なサーバー
            st.markdown("### APIキー不要で利用可能なサーバー")
            
            free_servers = [
                "📚 **Context7** - 公式ドキュメントアクセス",
                "🧠 **Sequential Thinking** - 多段階推論",
                "🎭 **Playwright** - ブラウザ自動化",
                "🧭 **Serena** - プロジェクト理解"
            ]
            
            cols = st.columns(2)
            for i, server in enumerate(free_servers):
                with cols[i % 2]:
                    st.success(server)
            
            st.divider()
            
            # コマンド生成セクション
            st.markdown("### 🚀 SuperClaudeコマンド生成")
            
            col1, col2 = st.columns([2, 1])
            
            with col1:
                # コマンドタイプ選択
                command_type = st.selectbox(
                    "コマンドタイプ",
                    ["/code", "/analyze", "/test", "/refactor", "/document", "/deploy"],
                    help="実行したいコマンドを選択"
                )
                
                # プロンプト入力
                prompt = st.text_area(
                    "プロンプト",
                    placeholder="例: React認証システムを実装",
                    height=100
                )
            
            with col2:
                # MCPサーバー選択
                st.markdown("**有効にするサーバー**")
                
                use_context7 = st.checkbox("Context7", value=True)
                use_sequential = st.checkbox("Sequential", value=False)
                use_magic = st.checkbox("Magic", value=False, disabled=not os.getenv("TWENTYFIRST_API_KEY"))
                use_playwright = st.checkbox("Playwright", value=False)
                use_morphllm = st.checkbox("Morphllm", value=False, disabled=not os.getenv("MORPH_API_KEY"))
                use_serena = st.checkbox("Serena", value=False)
            
            # コマンド生成
            if st.button("🎯 コマンド生成", type="primary", use_container_width=True):
                if prompt:
                    # コマンド構築
                    cmd_parts = [f"superclaude {command_type}"]
                    
                    # MCPサーバーフラグ追加
                    mcp_flags = []
                    if use_context7:
                        mcp_flags.append("--c7")
                    if use_sequential:
                        mcp_flags.append("--seq")
                    if use_magic and os.getenv("TWENTYFIRST_API_KEY"):
                        mcp_flags.append("--magic")
                    if use_playwright:
                        mcp_flags.append("--play")
                    if use_morphllm and os.getenv("MORPH_API_KEY"):
                        mcp_flags.append("--morph")
                    if use_serena:
                        mcp_flags.append("--serena")
                    
                    if mcp_flags:
                        cmd_parts.extend(mcp_flags)
                    
                    # プロンプト追加
                    cmd_parts.append(f'"{prompt}"')
                    
                    generated_command = " ".join(cmd_parts)
                    
                    st.success("✅ コマンドを生成しました")
                    st.code(generated_command, language="bash")
                    
                    # コピー用ボタン
                    st.info("上記のコマンドをコピーして実行してください")
                else:
                    st.error("プロンプトを入力してください")
            
            st.divider()
            
            # Claude設定ファイル表示（折りたたみ）
            with st.expander("📄 ~/.claude.json 設定例（上級者向け）"):
                st.code("""
{
  "mcpServers": {
    "context7": {
      "command": "npx",
      "args": ["-y", "@upstash/context7-mcp@latest"]
    },
    "sequential-thinking": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-sequential-thinking"]
    },
    "magic": {
      "command": "npx",
      "args": ["@21st-dev/magic"],
      "env": {"TWENTYFIRST_API_KEY": "${TWENTYFIRST_API_KEY}"}
    },
    "playwright": {
      "command": "npx",
      "args": ["@playwright/mcp@latest"]
    },
    "morphllm-fast-apply": {
      "command": "npx",
      "args": ["@morph-llm/morph-fast-apply"],
      "env": {"MORPH_API_KEY": "${MORPH_API_KEY}"}
    },
    "serena": {
      "command": "uv",
      "args": ["run", "serena", "start-mcp-server", "--context", "ide-assistant"],
      "cwd": "$HOME/.claude/serena"
    }
  }
}
                """, language="json")
        
        with tab3:
            st.subheader("🎯 使用パターン")
            
            # 自動起動パターン
            st.markdown("### 自動起動ロジック")
            
            activation_patterns = [
                ["ライブラリインポート、API名", "**context7**"],
                ["--think、デバッグ", "**sequential-thinking**"],
                ["component、UI、フロントエンド", "**magic**"],
                ["test、e2e、browser", "**playwright**"],
                ["複数ファイル編集、リファクタリング", "**morphllm-fast-apply**"],
                ["大規模プロジェクト、セッション", "**serena**"]
            ]
            
            for pattern, server in activation_patterns:
                col1, col2 = st.columns([2, 1])
                with col1:
                    st.write(f"リクエストに含まれる: {pattern}")
                with col2:
                    st.write(f"→ {server}")
            
            st.divider()
            
            # ワークフロー例
            st.markdown("### 一般的なワークフロー")
            
            workflows = {
                "🎓 学習": "context7 + sequential-thinking",
                "🌐 Web開発": "magic + context7 + playwright",
                "🏢 エンタープライズリファクタリング": "serena + morphllm + sequential-thinking",
                "🧩 複雑な分析": "sequential-thinking + context7 + serena"
            }
            
            for workflow, servers in workflows.items():
                st.info(f"{workflow}: {servers}")
        
            
            st.divider()
            
            # サーバーコントロール例
            st.markdown("### サーバーコントロール")
            
            st.code("""
# 特定のサーバーを有効化
/sc:analyze codebase/ --c7 --seq

# すべてのMCPサーバーを無効化
/sc:implement "simple function" --no-mcp

# すべてのサーバーを有効化
/sc:design "complex architecture" --all-mcp
            """, language="bash")
        
        # 統合ステータスサマリー（下部）
        st.divider()
        
        # クイックステータス
        status_cols = st.columns(len(MCP_SERVERS))
        for i, (server_id, server_info) in enumerate(MCP_SERVERS.items()):
            with status_cols[i]:
                if server_info['config'].get('enabled', False):
                    st.success(f"{server_info['icon']} ✓")
                else:
                    st.info(f"{server_info['icon']} -")
                st.caption(server_info['name'][:10])