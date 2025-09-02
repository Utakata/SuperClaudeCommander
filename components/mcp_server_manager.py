"""MCPサーバー統合管理コンポーネント"""

import streamlit as st
import os
from config.superclaude_config import MCP_SERVERS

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
            st.subheader("🔧 グローバル設定")
            
            # APIキー設定
            st.markdown("### APIキー設定")
            st.info("以下のAPIキーは有料サービス用です。設定は任意ですが、一部機能が制限されます。")
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Magic用APIキー
                st.markdown("**Magic (UI生成) - TWENTYFIRST_API_KEY**")
                twentyfirst_key = st.text_input(
                    "21st.dev APIキー",
                    value=os.getenv("TWENTYFIRST_API_KEY", ""),
                    type="password",
                    placeholder="your-api-key-here",
                    help="https://21st.dev でAPIキーを取得"
                )
                if twentyfirst_key:
                    os.environ["TWENTYFIRST_API_KEY"] = twentyfirst_key
                    st.success("✅ 設定済み")
                
            with col2:
                # Morphllm用APIキー
                st.markdown("**Morphllm (大規模リファクタリング) - MORPH_API_KEY**")
                morph_key = st.text_input(
                    "Morphllm APIキー",
                    value=os.getenv("MORPH_API_KEY", ""),
                    type="password",
                    placeholder="your-api-key-here",
                    help="Morphllm APIキーを入力"
                )
                if morph_key:
                    os.environ["MORPH_API_KEY"] = morph_key
                    st.success("✅ 設定済み")
            
            st.divider()
            
            # Claude設定ファイル表示
            st.markdown("### ~/.claude.json 設定例")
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