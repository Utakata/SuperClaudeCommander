"""SuperClaude Framework v4.0.8 コマンドジェネレーター
完全な22コマンド、14エージェント、6モード、MCPサーバー統合
"""

import streamlit as st
import os
from config.superclaude_framework_complete import (
    SUPERCLAUDE_COMMANDS,
    SUPERCLAUDE_AGENTS,
    BEHAVIORAL_MODES,
    ANALYSIS_FLAGS,
    MCP_SERVER_FLAGS,
    EXECUTION_FLAGS,
    COMMAND_CATEGORIES
)

class SuperClaudeCommandGenerator:
    """SuperClaude Frameworkコマンド生成機能"""
    
    def render(self):
        """コマンドジェネレーターUIをレンダリング"""
        st.header("🚀 SuperClaude Framework v4.0.8 コマンドジェネレーター")
        st.markdown("*22個のコマンド、14個のエージェント、6つの動作モード、完全なMCPサーバー統合*")
        
        # タブで機能を整理
        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "📝 コマンド生成",
            "🎯 クイックアクセス", 
            "🤖 エージェント選択",
            "⚙️ 詳細設定",
            "📚 リファレンス"
        ])
        
        with tab1:
            self._render_command_builder()
        
        with tab2:
            self._render_quick_access()
            
        with tab3:
            self._render_agent_selector()
            
        with tab4:
            self._render_advanced_settings()
            
        with tab5:
            self._render_reference()
    
    def _render_command_builder(self):
        """メインコマンドビルダー"""
        st.subheader("コマンドビルダー")
        
        col1, col2 = st.columns([3, 2])
        
        with col1:
            # カテゴリー選択
            categories = list(COMMAND_CATEGORIES.keys())
            selected_category = st.selectbox(
                "カテゴリー",
                ["すべて"] + categories,
                help="コマンドカテゴリーを選択"
            )
            
            # カテゴリーに基づくコマンドフィルタリング
            if selected_category == "すべて":
                available_commands = list(SUPERCLAUDE_COMMANDS.keys())
            else:
                available_commands = [
                    cmd for cmd, info in SUPERCLAUDE_COMMANDS.items()
                    if info.get("category") == selected_category
                ]
            
            # コマンド選択
            selected_command = st.selectbox(
                "コマンド選択",
                available_commands,
                format_func=lambda x: f"{SUPERCLAUDE_COMMANDS[x]['icon']} {SUPERCLAUDE_COMMANDS[x]['name']} ({x})"
            )
            
            # プロンプト/引数入力
            st.text_area(
                "プロンプト/引数",
                placeholder=f"例: {SUPERCLAUDE_COMMANDS[selected_command].get('syntax', '')}",
                height=100,
                key="command_prompt"
            )
        
        with col2:
            # コマンド情報表示
            if selected_command:
                cmd_info = SUPERCLAUDE_COMMANDS[selected_command]
                st.info(f"**{cmd_info['icon']} {cmd_info['name']}**\n\n{cmd_info['description']}")
                
                # 利用可能なフラグ
                if cmd_info.get('flags'):
                    st.markdown("**利用可能なフラグ:**")
                    for flag in cmd_info['flags']:
                        st.write(f"• {flag}")
                
                # 推奨MCPサーバー
                if cmd_info.get('mcp_servers'):
                    st.markdown("**推奨MCPサーバー:**")
                    for server in cmd_info['mcp_servers']:
                        st.write(f"• {server}")
        
        st.divider()
        
        # フラグとオプション選択
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("**🎯 分析深度**")
            analysis_depth = st.radio(
                "分析レベル",
                ["なし", "--think", "--think-hard", "--ultrathink"],
                horizontal=False,
                label_visibility="collapsed"
            )
        
        with col2:
            st.markdown("**🔌 MCPサーバー**")
            
            # APIキー状態チェック
            has_magic_key = bool(os.getenv("TWENTYFIRST_API_KEY"))
            has_morph_key = bool(os.getenv("MORPH_API_KEY"))
            
            mcp_servers = {
                "Context7 (--c7)": st.checkbox("Context7", value=False),
                "Sequential (--seq)": st.checkbox("Sequential Thinking", value=False),
                "Magic (--magic)": st.checkbox("Magic UI", value=False, disabled=not has_magic_key),
                "Playwright (--play)": st.checkbox("Playwright", value=False),
                "Morphllm (--morph)": st.checkbox("Morphllm", value=False, disabled=not has_morph_key),
                "Serena (--serena)": st.checkbox("Serena", value=False)
            }
        
        with col3:
            st.markdown("**⚙️ 実行制御**")
            execution_flags = {
                "--safe-mode": st.checkbox("セーフモード", value=False),
                "--validate": st.checkbox("事前検証", value=False),
                "--delegate": st.checkbox("委譲実行", value=False),
                "--loop": st.checkbox("反復改善", value=False)
            }
        
        st.divider()
        
        # エージェント選択（オプション）
        st.markdown("**🤖 エージェント指定（任意）**")
        
        agent_cols = st.columns(4)
        selected_agents = []
        
        for i, (agent_key, agent_info) in enumerate(SUPERCLAUDE_AGENTS.items()):
            with agent_cols[i % 4]:
                if st.checkbox(f"{agent_info['icon']} {agent_info['name'][:10]}...", key=f"agent_{agent_key}"):
                    selected_agents.append(agent_key)
        
        st.divider()
        
        # コマンド生成ボタン
        if st.button("🎯 コマンド生成", type="primary", use_container_width=True):
            command = self._generate_command(
                selected_command,
                st.session_state.get("command_prompt", ""),
                analysis_depth,
                mcp_servers,
                execution_flags,
                selected_agents
            )
            
            if command:
                st.success("✅ コマンドを生成しました")
                st.code(command, language="bash")
                
                # コマンド履歴に追加
                if "command_history" not in st.session_state:
                    st.session_state.command_history = []
                st.session_state.command_history.append(command)
                
                st.info("💡 上記のコマンドをClaude Codeにコピーして実行してください")
    
    def _render_quick_access(self):
        """クイックアクセステンプレート"""
        st.subheader("🎯 よく使うコマンドテンプレート")
        
        templates = {
            "🚀 新規プロジェクト開始": {
                "command": '/sc:brainstorm "プロジェクトアイデア" --strategy systematic',
                "description": "プロジェクトの要件発見から開始"
            },
            "🛠️ フルスタック実装": {
                "command": '/sc:implement "機能名" --type fullstack --c7 --magic',
                "description": "フロントエンドとバックエンドの完全実装"
            },
            "🔍 コード品質分析": {
                "command": '/sc:analyze . --focus quality --think-hard --seq',
                "description": "プロジェクト全体の品質分析"
            },
            "🔒 セキュリティ監査": {
                "command": '/sc:analyze . --focus security @agent-security-engineer',
                "description": "セキュリティ脆弱性の包括的チェック"
            },
            "🧪 テストスイート作成": {
                "command": '/sc:test --type unit --coverage --fix',
                "description": "単体テストの作成と実行"
            },
            "📊 ビジネス戦略分析": {
                "command": '/sc:business-panel "戦略内容" --mode discussion',
                "description": "9名の専門家による戦略評価"
            },
            "🔧 パフォーマンス最適化": {
                "command": '/sc:improve . --focus performance @agent-performance-engineer',
                "description": "システムパフォーマンスの改善"
            },
            "📖 APIドキュメント生成": {
                "command": '/sc:document --c7 @agent-technical-writer',
                "description": "包括的なAPIドキュメント作成"
            }
        }
        
        for title, template in templates.items():
            with st.expander(title):
                st.markdown(f"**説明:** {template['description']}")
                st.code(template['command'], language="bash")
                if st.button(f"使用", key=f"use_{title}"):
                    st.session_state.quick_command = template['command']
                    st.success("コマンドをコピーしました！")
    
    def _render_agent_selector(self):
        """エージェント選択ガイド"""
        st.subheader("🤖 専門エージェント選択ガイド")
        
        # エージェントカテゴリー
        agent_categories = {
            "アーキテクチャ": ["@agent-system-architect", "@agent-backend-architect", "@agent-frontend-architect", "@agent-devops-architect"],
            "開発": ["@agent-python-expert", "@agent-refactoring-expert"],
            "品質・セキュリティ": ["@agent-security-engineer", "@agent-quality-engineer", "@agent-performance-engineer"],
            "分析・設計": ["@agent-requirements-analyst", "@agent-root-cause-analyst"],
            "ドキュメント・学習": ["@agent-technical-writer", "@agent-learning-guide", "@agent-socratic-mentor"]
        }
        
        for category, agents in agent_categories.items():
            st.markdown(f"### {category}")
            
            cols = st.columns(2)
            for i, agent_key in enumerate(agents):
                if agent_key in SUPERCLAUDE_AGENTS:
                    agent_info = SUPERCLAUDE_AGENTS[agent_key]
                    with cols[i % 2]:
                        with st.expander(f"{agent_info['icon']} {agent_info['name']}"):
                            st.markdown(f"**説明:** {agent_info['description']}")
                            st.markdown("**専門分野:**")
                            for expertise in agent_info['expertise']:
                                st.write(f"• {expertise}")
                            st.markdown("**自動起動トリガー:**")
                            for trigger in agent_info['auto_triggers'][:3]:
                                st.write(f"• {trigger}")
                            st.code(f"{agent_key} \"タスク説明\"", language="bash")
    
    def _render_advanced_settings(self):
        """詳細設定"""
        st.subheader("⚙️ 詳細設定とフラグ")
        
        # 動作モード
        st.markdown("### 🎭 動作モード")
        
        mode_cols = st.columns(2)
        for i, (mode_key, mode_info) in enumerate(BEHAVIORAL_MODES.items()):
            with mode_cols[i % 2]:
                with st.expander(f"{mode_info['icon']} {mode_info['name']} ({mode_key})"):
                    st.markdown(f"**説明:** {mode_info['description']}")
                    st.markdown("**トリガー:**")
                    for trigger in mode_info['triggers']:
                        st.write(f"• {trigger}")
                    st.markdown("**特性:**")
                    for char in mode_info['characteristics']:
                        st.write(f"• {char}")
        
        # フラグリファレンス
        st.markdown("### 🚩 フラグリファレンス")
        
        tab1, tab2, tab3 = st.tabs(["分析フラグ", "MCPサーバーフラグ", "実行制御フラグ"])
        
        with tab1:
            for flag_key, flag_info in ANALYSIS_FLAGS.items():
                st.markdown(f"**{flag_key}** - {flag_info['name']}")
                st.write(f"説明: {flag_info['description']}")
                st.write(f"トリガー: {', '.join(flag_info['triggers'])}")
                st.divider()
        
        with tab2:
            for flag_key, flag_info in MCP_SERVER_FLAGS.items():
                st.markdown(f"**{flag_key}** - {flag_info['server']}")
                st.write(f"用途: {flag_info['purpose']}")
                st.divider()
        
        with tab3:
            for flag_key, flag_info in EXECUTION_FLAGS.items():
                st.markdown(f"**{flag_key}**")
                st.write(f"説明: {flag_info['description']}")
                st.write(f"トリガー: {', '.join(flag_info['triggers'])}")
                st.divider()
    
    def _render_reference(self):
        """コマンドリファレンス"""
        st.subheader("📚 SuperClaude Framework v4.0.8 完全リファレンス")
        
        # コマンド一覧
        st.markdown("### 📝 22個のコマンド")
        
        for category, command_names in COMMAND_CATEGORIES.items():
            st.markdown(f"#### {category.title()}")
            for cmd_key, cmd_info in SUPERCLAUDE_COMMANDS.items():
                if cmd_info['category'] == category:
                    with st.expander(f"{cmd_info['icon']} {cmd_info['name']} ({cmd_key})"):
                        st.markdown(f"**説明:** {cmd_info['description']}")
                        st.markdown(f"**構文:** `{cmd_info['syntax']}`")
                        if cmd_info.get('flags'):
                            st.markdown(f"**フラグ:** {', '.join(cmd_info['flags'])}")
                        if cmd_info.get('mcp_servers'):
                            st.markdown(f"**MCPサーバー:** {', '.join(cmd_info['mcp_servers'])}")
        
        # 統計情報
        st.markdown("### 📊 統計")
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("コマンド数", "22")
        with col2:
            st.metric("エージェント数", "14")
        with col3:
            st.metric("動作モード", "6")
        with col4:
            st.metric("MCPサーバー", "6")
    
    def _generate_command(self, command, prompt, analysis_depth, mcp_servers, execution_flags, agents):
        """コマンド文字列を生成"""
        if not prompt:
            st.error("プロンプトを入力してください")
            return None
        
        # 基本コマンド
        cmd_parts = [command]
        
        # プロンプト追加
        cmd_parts.append(f'"{prompt}"')
        
        # 分析フラグ
        if analysis_depth != "なし":
            cmd_parts.append(analysis_depth)
        
        # MCPサーバーフラグ
        for server_name, enabled in mcp_servers.items():
            if enabled:
                flag = server_name.split("(")[1].strip(")")
                cmd_parts.append(flag)
        
        # 実行制御フラグ
        for flag, enabled in execution_flags.items():
            if enabled:
                cmd_parts.append(flag)
        
        # エージェント指定
        for agent in agents:
            cmd_parts.append(agent)
        
        return " ".join(cmd_parts)