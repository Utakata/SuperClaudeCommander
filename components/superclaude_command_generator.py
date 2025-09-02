"""SuperClaude Framework v4.0.8 コマンドジェネレーター
完全な22コマンド、14エージェント、6モード、MCPサーバー統合
リアルタイムプレビューと複数コマンド組み合わせ対応
"""

import streamlit as st
import os
import json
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
    
    def __init__(self):
        # セッション状態の初期化
        if 'command_queue' not in st.session_state:
            st.session_state.command_queue = []
        if 'current_command_config' not in st.session_state:
            st.session_state.current_command_config = {}
        if 'preview_mode' not in st.session_state:
            st.session_state.preview_mode = True
        if 'selected_template' not in st.session_state:
            st.session_state.selected_template = None
            
    def render(self):
        """コマンドジェネレーターUIをレンダリング"""
        st.header("🚀 SuperClaude Framework v4.0.8 コマンドジェネレーター")
        st.markdown("*GitHubリファレンス準拠 - 完全なコマンド生成システム*")
        
        # リアルタイムプレビュー切り替え
        col1, col2 = st.columns([4, 1])
        with col2:
            st.session_state.preview_mode = st.checkbox(
                "リアルタイムプレビュー",
                value=st.session_state.preview_mode,
                help="コマンドをリアルタイムでプレビュー"
            )
        
        # タブで機能を整理
        tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
            "📝 コマンドビルダー",
            "🎯 テンプレート",
            "🔗 複数コマンド",
            "🤖 エージェント",
            "⚙️ 詳細設定",
            "📚 リファレンス"
        ])
        
        with tab1:
            self._render_command_builder()
        
        with tab2:
            self._render_template_manager()
            
        with tab3:
            self._render_multi_command()
            
        with tab4:
            self._render_agent_selector()
            
        with tab5:
            self._render_advanced_settings()
            
        with tab6:
            self._render_reference()
        
        # リアルタイムプレビューエリア
        if st.session_state.preview_mode:
            self._render_preview()
    
    def _render_command_builder(self):
        """メインコマンドビルダー"""
        st.subheader("📝 コマンドビルダー")
        
        col1, col2 = st.columns([3, 2])
        
        with col1:
            # カテゴリー選択
            categories = list(COMMAND_CATEGORIES.keys())
            selected_category = st.selectbox(
                "カテゴリー",
                ["すべて"] + categories,
                help="コマンドカテゴリーを選択",
                key="cmd_category"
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
                format_func=lambda x: f"{SUPERCLAUDE_COMMANDS[x]['icon']} {SUPERCLAUDE_COMMANDS[x]['name']} ({x})",
                key="selected_command"
            )
            
            # コマンド引数入力
            prompt_text = st.text_area(
                "プロンプト/引数",
                placeholder=f"例: {SUPERCLAUDE_COMMANDS[selected_command].get('syntax', '')}",
                height=100,
                key="command_prompt",
                help="コマンドに渡す引数やプロンプトを入力"
            )
            
            # 現在の設定を保存
            st.session_state.current_command_config = {
                'command': selected_command,
                'prompt': prompt_text
            }
        
        with col2:
            # コマンド情報表示
            if selected_command:
                cmd_info = SUPERCLAUDE_COMMANDS[selected_command]
                st.info(f"**{cmd_info['icon']} {cmd_info['name']}**\n\n{cmd_info['description']}")
                
                # 構文例
                if cmd_info.get('syntax'):
                    st.code(cmd_info['syntax'], language='bash')
                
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
        self._render_flag_selection()
        
        st.divider()
        
        # エージェント選択（オプション）
        self._render_agent_selection()
        
        st.divider()
        
        # アクションボタン
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            if st.button("➕ キューに追加", type="secondary", use_container_width=True):
                self._add_to_queue()
                
        with col2:
            if st.button("🎯 生成", type="primary", use_container_width=True):
                self._generate_single_command()
                
        with col3:
            if st.button("🗑️ クリア", use_container_width=True):
                self._clear_current()
                
        with col4:
            if st.button("📋 コピー", use_container_width=True):
                self._copy_command()
    
    def _render_template_manager(self):
        """テンプレート管理（編集可能）"""
        st.subheader("🎯 コマンドテンプレート")
        
        templates = {
            "🚀 新規プロジェクト開始": {
                "command": "/sc:brainstorm",
                "default_prompt": "プロジェクトアイデア",
                "flags": ["--strategy systematic"],
                "description": "プロジェクトの要件発見から開始"
            },
            "🛠️ フルスタック実装": {
                "command": "/sc:implement",
                "default_prompt": "機能名",
                "flags": ["--type fullstack", "--c7", "--magic"],
                "description": "フロントエンドとバックエンドの完全実装"
            },
            "🔍 コード品質分析": {
                "command": "/sc:analyze",
                "default_prompt": ".",
                "flags": ["--focus quality", "--think-hard", "--seq"],
                "description": "プロジェクト全体の品質分析"
            },
            "🔒 セキュリティ監査": {
                "command": "/sc:analyze",
                "default_prompt": ".",
                "flags": ["--focus security"],
                "agents": ["@agent-security-engineer"],
                "description": "セキュリティ脆弱性の包括的チェック"
            },
            "🧪 テストスイート作成": {
                "command": "/sc:test",
                "default_prompt": "",
                "flags": ["--type unit", "--coverage", "--fix"],
                "description": "単体テストの作成と実行"
            },
            "📊 ビジネス戦略分析": {
                "command": "/sc:business-panel",
                "default_prompt": "戦略内容",
                "flags": ["--mode discussion"],
                "description": "9名の専門家による戦略評価"
            },
            "🔧 パフォーマンス最適化": {
                "command": "/sc:improve",
                "default_prompt": ".",
                "flags": ["--focus performance"],
                "agents": ["@agent-performance-engineer"],
                "description": "システムパフォーマンスの改善"
            },
            "📖 APIドキュメント生成": {
                "command": "/sc:document",
                "default_prompt": "",
                "flags": ["--c7"],
                "agents": ["@agent-technical-writer"],
                "description": "包括的なAPIドキュメント作成"
            }
        }
        
        # テンプレート選択
        selected_template_name = st.selectbox(
            "テンプレート選択",
            list(templates.keys()),
            key="template_selector"
        )
        
        if selected_template_name:
            template = templates[selected_template_name]
            
            # テンプレート情報表示
            with st.expander("📋 テンプレート詳細", expanded=True):
                st.markdown(f"**説明:** {template['description']}")
                st.markdown(f"**基本コマンド:** `{template['command']}`")
                
                # 編集可能なフォーム
                st.markdown("### 📝 カスタマイズ")
                
                # プロンプト編集
                edited_prompt = st.text_area(
                    "プロンプト/引数",
                    value=template['default_prompt'],
                    key=f"template_prompt_{selected_template_name}",
                    help="テンプレートのプロンプトを編集"
                )
                
                # フラグ編集
                st.markdown("**フラグ選択:**")
                selected_flags = {}
                
                # テンプレートのデフォルトフラグ
                default_flags = template.get('flags', [])
                
                col1, col2 = st.columns(2)
                
                with col1:
                    for flag in ["--think", "--think-hard", "--ultrathink"]:
                        selected_flags[flag] = st.checkbox(
                            flag,
                            value=flag in default_flags,
                            key=f"template_flag_{selected_template_name}_{flag}"
                        )
                    
                    for flag in ["--safe-mode", "--validate", "--delegate", "--loop"]:
                        selected_flags[flag] = st.checkbox(
                            flag,
                            value=flag in default_flags,
                            key=f"template_flag2_{selected_template_name}_{flag}"
                        )
                
                with col2:
                    for flag in ["--c7", "--seq", "--magic", "--play", "--morph", "--serena"]:
                        # APIキーチェック
                        disabled = False
                        if flag == "--magic" and not os.getenv("TWENTYFIRST_API_KEY"):
                            disabled = True
                        if flag == "--morph" and not os.getenv("MORPH_API_KEY"):
                            disabled = True
                            
                        selected_flags[flag] = st.checkbox(
                            f"{flag} {'(要APIキー)' if disabled else ''}",
                            value=flag in default_flags,
                            key=f"template_mcp_{selected_template_name}_{flag}",
                            disabled=disabled
                        )
                
                # エージェント選択
                selected_agents = []
                if template.get('agents'):
                    st.markdown("**推奨エージェント:**")
                    for agent in template['agents']:
                        if st.checkbox(
                            f"{SUPERCLAUDE_AGENTS[agent]['icon']} {SUPERCLAUDE_AGENTS[agent]['name']} ({agent})",
                            value=True,
                            key=f"template_agent_{selected_template_name}_{agent}"
                        ):
                            selected_agents.append(agent)
                
                # アクションボタン
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    if st.button("✅ 適用", type="primary", key=f"apply_{selected_template_name}"):
                        # コマンド生成
                        cmd_parts = [template['command']]
                        if edited_prompt:
                            cmd_parts.append(f'"{edited_prompt}"')
                        
                        # フラグ追加
                        for flag, selected in selected_flags.items():
                            if selected:
                                cmd_parts.append(flag)
                        
                        # エージェント追加
                        if selected_agents:
                            for agent in selected_agents:
                                cmd_parts.append(agent)
                        
                        command = " ".join(cmd_parts)
                        st.session_state.generated_command = command
                        st.success("✅ テンプレートを適用しました")
                        st.code(command, language="bash")
                
                with col2:
                    if st.button("➕ キューに追加", key=f"queue_{selected_template_name}"):
                        # コマンド生成してキューに追加
                        cmd_parts = [template['command']]
                        if edited_prompt:
                            cmd_parts.append(f'"{edited_prompt}"')
                        
                        for flag, selected in selected_flags.items():
                            if selected:
                                cmd_parts.append(flag)
                        
                        if selected_agents:
                            for agent in selected_agents:
                                cmd_parts.append(agent)
                        
                        command = " ".join(cmd_parts)
                        st.session_state.command_queue.append(command)
                        st.success(f"✅ キューに追加しました（{len(st.session_state.command_queue)}個）")
                
                with col3:
                    if st.button("❌ キャンセル", key=f"cancel_{selected_template_name}"):
                        st.session_state.selected_template = None
                        st.info("テンプレート選択をキャンセルしました")
    
    def _render_multi_command(self):
        """複数コマンド組み合わせ"""
        st.subheader("🔗 複数コマンドの組み合わせ")
        
        # コマンドキュー表示
        st.markdown("### 📋 コマンドキュー")
        
        if st.session_state.command_queue:
            for i, cmd in enumerate(st.session_state.command_queue):
                col1, col2, col3 = st.columns([6, 1, 1])
                
                with col1:
                    st.code(cmd, language="bash")
                
                with col2:
                    if st.button("⬆", key=f"up_{i}"):
                        if i > 0:
                            st.session_state.command_queue[i], st.session_state.command_queue[i-1] = \
                                st.session_state.command_queue[i-1], st.session_state.command_queue[i]
                            st.rerun()
                
                with col3:
                    if st.button("🗑️", key=f"del_{i}"):
                        st.session_state.command_queue.pop(i)
                        st.rerun()
            
            st.divider()
            
            # 組み合わせオプション
            st.markdown("### ⚙️ 組み合わせ設定")
            
            combine_mode = st.radio(
                "実行モード",
                ["順次実行 (&&)", "パイプライン (|)", "並列実行 (&)", "個別実行"],
                key="combine_mode"
            )
            
            # 最終コマンド生成
            col1, col2, col3 = st.columns(3)
            
            with col1:
                if st.button("🎯 すべて生成", type="primary", use_container_width=True):
                    if combine_mode == "順次実行 (&&)":
                        combined = " && ".join(st.session_state.command_queue)
                    elif combine_mode == "パイプライン (|)":
                        combined = " | ".join(st.session_state.command_queue)
                    elif combine_mode == "並列実行 (&)":
                        combined = " & ".join(st.session_state.command_queue)
                    else:  # 個別実行
                        combined = "\n".join(st.session_state.command_queue)
                    
                    st.success("✅ コマンドを生成しました")
                    st.code(combined, language="bash")
                    st.session_state.final_command = combined
            
            with col2:
                if st.button("🗑️ キューをクリア", use_container_width=True):
                    st.session_state.command_queue = []
                    st.success("キューをクリアしました")
                    st.rerun()
            
            with col3:
                if st.button("💾 保存", use_container_width=True):
                    # コマンドキューを保存
                    saved_data = {
                        'commands': st.session_state.command_queue,
                        'mode': combine_mode
                    }
                    st.download_button(
                        "📥 ダウンロード",
                        data=json.dumps(saved_data, indent=2),
                        file_name="command_queue.json",
                        mime="application/json"
                    )
        else:
            st.info("コマンドキューが空です。コマンドビルダーまたはテンプレートから追加してください。")
    
    def _render_flag_selection(self):
        """フラグ選択UI"""
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("**🎯 分析深度**")
            analysis_depth = st.radio(
                "分析レベル",
                ["なし", "--think", "--think-hard", "--ultrathink"],
                horizontal=False,
                label_visibility="collapsed",
                key="analysis_depth"
            )
            st.session_state.current_command_config['analysis'] = analysis_depth
        
        with col2:
            st.markdown("**🔌 MCPサーバー**")
            
            # APIキー状態チェック
            has_magic_key = bool(os.getenv("TWENTYFIRST_API_KEY"))
            has_morph_key = bool(os.getenv("MORPH_API_KEY"))
            
            mcp_servers = {}
            mcp_servers["--c7"] = st.checkbox("Context7", value=False, key="mcp_c7")
            mcp_servers["--seq"] = st.checkbox("Sequential", value=False, key="mcp_seq")
            mcp_servers["--magic"] = st.checkbox("Magic UI", value=False, disabled=not has_magic_key, key="mcp_magic")
            mcp_servers["--play"] = st.checkbox("Playwright", value=False, key="mcp_play")
            mcp_servers["--morph"] = st.checkbox("Morphllm", value=False, disabled=not has_morph_key, key="mcp_morph")
            mcp_servers["--serena"] = st.checkbox("Serena", value=False, key="mcp_serena")
            
            st.session_state.current_command_config['mcp'] = mcp_servers
        
        with col3:
            st.markdown("**⚙️ 実行制御**")
            execution_flags = {}
            execution_flags["--safe-mode"] = st.checkbox("セーフモード", value=False, key="exec_safe")
            execution_flags["--validate"] = st.checkbox("事前検証", value=False, key="exec_validate")
            execution_flags["--delegate"] = st.checkbox("委譲実行", value=False, key="exec_delegate")
            execution_flags["--loop"] = st.checkbox("反復改善", value=False, key="exec_loop")
            
            st.session_state.current_command_config['execution'] = execution_flags
    
    def _render_agent_selection(self):
        """エージェント選択UI"""
        st.markdown("**🤖 エージェント指定（任意）**")
        
        agent_cols = st.columns(4)
        selected_agents = []
        
        for i, (agent_key, agent_info) in enumerate(SUPERCLAUDE_AGENTS.items()):
            with agent_cols[i % 4]:
                if st.checkbox(
                    f"{agent_info['icon']} {agent_info['name'][:10]}...",
                    key=f"agent_{agent_key}"
                ):
                    selected_agents.append(agent_key)
        
        st.session_state.current_command_config['agents'] = selected_agents
    
    def _render_preview(self):
        """リアルタイムプレビュー"""
        with st.container():
            st.markdown("### 👁️ リアルタイムプレビュー")
            
            # 現在のコマンドを生成
            command = self._build_current_command()
            
            if command:
                st.code(command, language="bash")
                
                # コマンド解析
                with st.expander("📊 コマンド解析", expanded=False):
                    parts = command.split()
                    st.markdown(f"**基本コマンド:** `{parts[0] if parts else ''}`")
                    
                    if len(parts) > 1:
                        st.markdown("**引数とフラグ:**")
                        for part in parts[1:]:
                            if part.startswith("--"):
                                st.write(f"• フラグ: `{part}`")
                            elif part.startswith("@"):
                                st.write(f"• エージェント: `{part}`")
                            elif part.startswith('"'):
                                st.write(f"• プロンプト: {part}")
            else:
                st.info("コマンドを構築してください")
    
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
                            
                            # このエージェントを使用
                            if st.button(f"使用", key=f"use_agent_{agent_key}"):
                                if 'agents' not in st.session_state.current_command_config:
                                    st.session_state.current_command_config['agents'] = []
                                if agent_key not in st.session_state.current_command_config['agents']:
                                    st.session_state.current_command_config['agents'].append(agent_key)
                                    st.success(f"{agent_info['name']}を追加しました")
    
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
                    
                    # このモードを使用
                    if st.button(f"使用", key=f"use_mode_{mode_key}"):
                        st.session_state.current_command_config['mode'] = mode_key
                        st.success(f"{mode_info['name']}を選択しました")
        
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
        st.markdown("### 📝 22個の公式コマンド")
        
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
                        
                        # このコマンドを使用
                        if st.button(f"使用", key=f"use_cmd_{cmd_key}"):
                            st.session_state.current_command_config['command'] = cmd_key
                            st.success(f"{cmd_info['name']}を選択しました")
        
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
    
    def _build_current_command(self):
        """現在の設定からコマンドを構築"""
        if not st.session_state.current_command_config:
            return None
        
        config = st.session_state.current_command_config
        
        # 基本コマンド
        command = config.get('command', '')
        if not command:
            return None
        
        cmd_parts = [command]
        
        # プロンプト
        prompt = config.get('prompt', '')
        if prompt:
            cmd_parts.append(f'"{prompt}"')
        
        # 分析フラグ
        analysis = config.get('analysis', 'なし')
        if analysis != 'なし':
            cmd_parts.append(analysis)
        
        # MCPサーバー
        mcp = config.get('mcp', {})
        for flag, enabled in mcp.items():
            if enabled:
                cmd_parts.append(flag)
        
        # 実行フラグ
        execution = config.get('execution', {})
        for flag, enabled in execution.items():
            if enabled:
                cmd_parts.append(flag)
        
        # エージェント
        agents = config.get('agents', [])
        for agent in agents:
            cmd_parts.append(agent)
        
        # 動作モード
        mode = config.get('mode', '')
        if mode:
            cmd_parts.append(mode)
        
        return " ".join(cmd_parts)
    
    def _add_to_queue(self):
        """現在のコマンドをキューに追加"""
        command = self._build_current_command()
        if command:
            st.session_state.command_queue.append(command)
            st.success(f"✅ キューに追加しました（{len(st.session_state.command_queue)}個）")
        else:
            st.error("コマンドを構築してください")
    
    def _generate_single_command(self):
        """単一コマンドを生成"""
        command = self._build_current_command()
        if command:
            st.session_state.generated_command = command
            st.success("✅ コマンドを生成しました")
            st.code(command, language="bash")
            st.info("💡 上記のコマンドをClaude Codeにコピーして実行してください")
        else:
            st.error("コマンドを構築してください")
    
    def _clear_current(self):
        """現在の設定をクリア"""
        st.session_state.current_command_config = {}
        st.success("設定をクリアしました")
        st.rerun()
    
    def _copy_command(self):
        """コマンドをクリップボードにコピー（表示）"""
        command = self._build_current_command()
        if command:
            st.code(command, language="bash")
            st.info("上記のコマンドを手動でコピーしてください")
        else:
            st.error("コマンドがありません")