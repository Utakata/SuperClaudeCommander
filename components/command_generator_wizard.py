"""SuperClaude Framework v4.0.8 コマンドジェネレーター ウィザード版
ステップバイステップでコマンドを生成する直感的なインターフェース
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

class CommandGeneratorWizard:
    """ステップバイステップのコマンド生成ウィザード"""
    
    def __init__(self):
        # セッション状態の初期化
        if 'wizard_step' not in st.session_state:
            st.session_state.wizard_step = 1
        if 'wizard_config' not in st.session_state:
            st.session_state.wizard_config = {}
        if 'generated_commands' not in st.session_state:
            st.session_state.generated_commands = []
    
    def render(self):
        """ウィザードUIをレンダリング"""
        
        # ヘッダーとプログレスバー
        st.markdown("## 🎯 SuperClaude コマンド生成ウィザード")
        progress = st.session_state.wizard_step / 5
        st.progress(progress)
        
        # 現在のステップ表示
        steps = ["コマンド選択", "引数入力", "オプション設定", "エージェント選択", "確認・生成"]
        st.markdown(f"**ステップ {st.session_state.wizard_step}/5: {steps[st.session_state.wizard_step - 1]}**")
        
        # 各ステップのレンダリング
        if st.session_state.wizard_step == 1:
            self._render_step1_command()
        elif st.session_state.wizard_step == 2:
            self._render_step2_arguments()
        elif st.session_state.wizard_step == 3:
            self._render_step3_options()
        elif st.session_state.wizard_step == 4:
            self._render_step4_agents()
        elif st.session_state.wizard_step == 5:
            self._render_step5_confirm()
        
        # ナビゲーションボタン
        self._render_navigation()
    
    def _render_step1_command(self):
        """ステップ1: コマンド選択"""
        st.markdown("### 📌 ステップ1: 実行したいコマンドを選択")
        
        # よく使うコマンドのクイック選択
        st.markdown("#### ⭐ よく使うコマンド")
        popular_commands = {
            "/sc:brainstorm": "🧠 ブレインストーミング - アイデア探索",
            "/sc:implement": "🛠️ 実装 - 機能開発",
            "/sc:analyze": "🔍 分析 - コード解析",
            "/sc:test": "🧪 テスト - テスト作成",
            "/sc:document": "📖 ドキュメント - 文書作成"
        }
        
        cols = st.columns(2)
        for i, (cmd, label) in enumerate(popular_commands.items()):
            with cols[i % 2]:
                if st.button(label, key=f"quick_{cmd}", use_container_width=True):
                    st.session_state.wizard_config['command'] = cmd
                    st.session_state.wizard_step = 2
                    st.rerun()
        
        st.divider()
        
        # カテゴリー別選択
        st.markdown("#### 📂 カテゴリーから選択")
        
        category = st.selectbox(
            "カテゴリー",
            list(COMMAND_CATEGORIES.keys()),
            help="作業内容に合ったカテゴリーを選択"
        )
        
        # カテゴリー内のコマンド表示
        category_commands = [
            cmd for cmd, info in SUPERCLAUDE_COMMANDS.items()
            if info.get("category") == category
        ]
        
        for cmd in category_commands:
            info = SUPERCLAUDE_COMMANDS[cmd]
            col1, col2 = st.columns([4, 1])
            
            with col1:
                st.markdown(f"**{info['icon']} {info['name']}** `{cmd}`")
                st.caption(info['description'])
            
            with col2:
                if st.button("選択", key=f"select_{cmd}"):
                    st.session_state.wizard_config['command'] = cmd
                    st.session_state.wizard_step = 2
                    st.rerun()
    
    def _render_step2_arguments(self):
        """ステップ2: 引数入力"""
        st.markdown("### ✏️ ステップ2: コマンドの詳細を入力")
        
        selected_cmd = st.session_state.wizard_config.get('command', '')
        if selected_cmd:
            cmd_info = SUPERCLAUDE_COMMANDS[selected_cmd]
            
            # コマンド情報表示
            st.info(f"選択中: **{cmd_info['icon']} {cmd_info['name']}** (`{selected_cmd}`)")
            
            # 構文例表示
            if cmd_info.get('syntax'):
                st.markdown("**構文例:**")
                st.code(cmd_info['syntax'], language='bash')
            
            # プロンプト/引数入力
            st.markdown("**実行内容を入力してください:**")
            
            # コマンドに応じた入力ヘルプ
            placeholders = {
                "/sc:brainstorm": "例: ECサイトの新機能アイデア",
                "/sc:implement": "例: ユーザー認証システム",
                "/sc:analyze": "例: ./src または 特定のファイルパス",
                "/sc:test": "例: UserService クラスのテスト",
                "/sc:document": "例: REST API のドキュメント"
            }
            
            prompt = st.text_area(
                "プロンプト/引数",
                placeholder=placeholders.get(selected_cmd, "実行したい内容を入力"),
                height=100,
                key="wizard_prompt"
            )
            
            st.session_state.wizard_config['prompt'] = prompt
            
            # テンプレート提案
            if selected_cmd in ["/sc:brainstorm", "/sc:implement"]:
                with st.expander("💡 入力例を見る"):
                    examples = {
                        "/sc:brainstorm": [
                            "SaaSプラットフォームの料金体系",
                            "モバイルアプリのユーザーエンゲージメント向上策",
                            "AIを活用した新サービスのアイデア"
                        ],
                        "/sc:implement": [
                            "JWT認証を使ったログインシステム",
                            "リアルタイムチャット機能",
                            "ファイルアップロード機能"
                        ]
                    }
                    
                    for example in examples.get(selected_cmd, []):
                        if st.button(f"使用: {example}", key=f"ex_{example}"):
                            st.session_state.wizard_config['prompt'] = example
                            st.rerun()
    
    def _render_step3_options(self):
        """ステップ3: オプション設定"""
        st.markdown("### ⚙️ ステップ3: オプション設定（任意）")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 🎯 分析深度")
            
            analysis_options = {
                "標準": "なし",
                "詳細分析 (--think)": "--think",
                "深い分析 (--think-hard)": "--think-hard",
                "最大深度 (--ultrathink)": "--ultrathink"
            }
            
            selected_analysis = st.radio(
                "分析レベル",
                list(analysis_options.keys()),
                help="より詳細な分析が必要な場合に選択"
            )
            
            st.session_state.wizard_config['analysis'] = analysis_options[selected_analysis]
            
            st.markdown("#### ⚡ 実行モード")
            
            execution_modes = []
            if st.checkbox("🔒 セーフモード", help="安全な実行を保証"):
                execution_modes.append("--safe-mode")
            if st.checkbox("✅ 事前検証", help="実行前にリスク評価"):
                execution_modes.append("--validate")
            if st.checkbox("🔄 反復改善", help="結果を段階的に改善"):
                execution_modes.append("--loop")
            if st.checkbox("👥 並列実行", help="サブタスクを並列処理"):
                execution_modes.append("--delegate")
            
            st.session_state.wizard_config['execution'] = execution_modes
        
        with col2:
            st.markdown("#### 🔌 MCPサーバー（拡張機能）")
            
            # APIキー状態チェック
            has_magic_key = bool(os.getenv("TWENTYFIRST_API_KEY"))
            has_morph_key = bool(os.getenv("MORPH_API_KEY"))
            
            mcp_servers = []
            
            if st.checkbox("📚 Context7", help="ドキュメント参照"):
                mcp_servers.append("--c7")
            
            if st.checkbox("🧠 Sequential", help="段階的思考"):
                mcp_servers.append("--seq")
            
            if st.checkbox("✨ Magic UI", help="UI生成", disabled=not has_magic_key):
                if has_magic_key:
                    mcp_servers.append("--magic")
            
            if st.checkbox("🎭 Playwright", help="ブラウザテスト"):
                mcp_servers.append("--play")
            
            if st.checkbox("🔄 Morphllm", help="一括変換", disabled=not has_morph_key):
                if has_morph_key:
                    mcp_servers.append("--morph")
            
            if st.checkbox("💾 Serena", help="プロジェクトメモリ"):
                mcp_servers.append("--serena")
            
            st.session_state.wizard_config['mcp'] = mcp_servers
            
            # 動作モード
            st.markdown("#### 🎭 動作モード")
            
            mode_options = {
                "標準": "",
                "ブレインストーミング": "--brainstorm",
                "内省的": "--introspect",
                "タスク管理": "--task-manage",
                "オーケストレーション": "--orchestrate",
                "トークン効率": "--token-efficient"
            }
            
            selected_mode = st.selectbox(
                "モード選択",
                list(mode_options.keys()),
                help="作業スタイルを選択"
            )
            
            st.session_state.wizard_config['mode'] = mode_options[selected_mode]
    
    def _render_step4_agents(self):
        """ステップ4: エージェント選択"""
        st.markdown("### 🤖 ステップ4: 専門エージェント選択（任意）")
        st.caption("特定の専門知識が必要な場合に選択してください")
        
        # 推奨エージェント表示
        selected_cmd = st.session_state.wizard_config.get('command', '')
        
        # コマンドに基づく推奨
        recommendations = {
            "/sc:implement": ["@agent-backend-architect", "@agent-frontend-architect"],
            "/sc:analyze": ["@agent-security-engineer", "@agent-performance-engineer"],
            "/sc:test": ["@agent-quality-engineer"],
            "/sc:document": ["@agent-technical-writer"],
            "/sc:troubleshoot": ["@agent-root-cause-analyst"],
            "/sc:design": ["@agent-system-architect"]
        }
        
        recommended = recommendations.get(selected_cmd, [])
        
        if recommended:
            st.markdown("#### ⭐ 推奨エージェント")
            for agent_key in recommended:
                if agent_key in SUPERCLAUDE_AGENTS:
                    agent = SUPERCLAUDE_AGENTS[agent_key]
                    col1, col2 = st.columns([4, 1])
                    
                    with col1:
                        st.markdown(f"**{agent['icon']} {agent['name']}**")
                        st.caption(agent['description'])
                    
                    with col2:
                        if st.checkbox("選択", key=f"rec_{agent_key}"):
                            if 'agents' not in st.session_state.wizard_config:
                                st.session_state.wizard_config['agents'] = []
                            if agent_key not in st.session_state.wizard_config['agents']:
                                st.session_state.wizard_config['agents'].append(agent_key)
        
        st.divider()
        
        # カテゴリー別エージェント
        st.markdown("#### 📂 カテゴリー別エージェント")
        
        agent_categories = {
            "アーキテクチャ": ["@agent-system-architect", "@agent-backend-architect", "@agent-frontend-architect"],
            "品質・セキュリティ": ["@agent-security-engineer", "@agent-quality-engineer", "@agent-performance-engineer"],
            "分析・設計": ["@agent-requirements-analyst", "@agent-root-cause-analyst"],
            "開発": ["@agent-python-expert", "@agent-refactoring-expert", "@agent-devops-architect"]
        }
        
        selected_category = st.selectbox("カテゴリー", list(agent_categories.keys()))
        
        for agent_key in agent_categories[selected_category]:
            if agent_key in SUPERCLAUDE_AGENTS:
                agent = SUPERCLAUDE_AGENTS[agent_key]
                col1, col2 = st.columns([4, 1])
                
                with col1:
                    st.markdown(f"**{agent['icon']} {agent['name']}**")
                    st.caption(agent['description'])
                
                with col2:
                    if st.checkbox("選択", key=f"cat_{agent_key}"):
                        if 'agents' not in st.session_state.wizard_config:
                            st.session_state.wizard_config['agents'] = []
                        if agent_key not in st.session_state.wizard_config['agents']:
                            st.session_state.wizard_config['agents'].append(agent_key)
    
    def _render_step5_confirm(self):
        """ステップ5: 確認と生成"""
        st.markdown("### ✅ ステップ5: コマンド確認と生成")
        
        # 設定サマリー
        config = st.session_state.wizard_config
        
        st.markdown("#### 📋 設定内容")
        
        # コマンド情報
        if 'command' in config:
            cmd_info = SUPERCLAUDE_COMMANDS[config['command']]
            st.markdown(f"**コマンド:** {cmd_info['icon']} {cmd_info['name']} (`{config['command']}`)")
        
        if 'prompt' in config and config['prompt']:
            st.markdown(f"**引数:** {config['prompt']}")
        
        if 'analysis' in config and config['analysis'] != "なし":
            st.markdown(f"**分析深度:** {config['analysis']}")
        
        if 'execution' in config and config['execution']:
            st.markdown(f"**実行モード:** {', '.join(config['execution'])}")
        
        if 'mcp' in config and config['mcp']:
            st.markdown(f"**MCPサーバー:** {', '.join(config['mcp'])}")
        
        if 'mode' in config and config['mode']:
            st.markdown(f"**動作モード:** {config['mode']}")
        
        if 'agents' in config and config['agents']:
            agent_names = [SUPERCLAUDE_AGENTS[a]['name'] for a in config['agents'] if a in SUPERCLAUDE_AGENTS]
            st.markdown(f"**エージェント:** {', '.join(agent_names)}")
        
        st.divider()
        
        # 生成されるコマンド
        st.markdown("#### 🎯 生成コマンド")
        
        command = self._build_command()
        st.code(command, language='bash')
        
        # アクションボタン
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("📋 コピー用に表示", type="primary", use_container_width=True):
                st.success("✅ 上記のコマンドをClaude Codeにコピーしてください")
                
                # 履歴に追加
                if 'generated_commands' not in st.session_state:
                    st.session_state.generated_commands = []
                st.session_state.generated_commands.append(command)
        
        with col2:
            if st.button("➕ 新しいコマンド", use_container_width=True):
                # 設定をリセットして最初から
                st.session_state.wizard_config = {}
                st.session_state.wizard_step = 1
                st.rerun()
        
        with col3:
            if st.button("📝 設定を編集", use_container_width=True):
                st.session_state.wizard_step = 1
                st.rerun()
        
        # 生成履歴
        if st.session_state.generated_commands:
            st.divider()
            st.markdown("#### 📜 生成履歴")
            for i, cmd in enumerate(reversed(st.session_state.generated_commands[-5:])):
                with st.expander(f"コマンド {len(st.session_state.generated_commands) - i}"):
                    st.code(cmd, language='bash')
    
    def _render_navigation(self):
        """ナビゲーションボタン"""
        st.divider()
        
        col1, col2, col3 = st.columns([1, 3, 1])
        
        with col1:
            if st.session_state.wizard_step > 1:
                if st.button("⬅️ 戻る", use_container_width=True):
                    st.session_state.wizard_step -= 1
                    st.rerun()
        
        with col3:
            if st.session_state.wizard_step < 5:
                # 必須項目のチェック
                can_proceed = True
                if st.session_state.wizard_step == 1:
                    can_proceed = 'command' in st.session_state.wizard_config
                elif st.session_state.wizard_step == 2:
                    can_proceed = 'prompt' in st.session_state.wizard_config
                
                if st.button("次へ ➡️", use_container_width=True, disabled=not can_proceed):
                    st.session_state.wizard_step += 1
                    st.rerun()
    
    def _build_command(self):
        """設定からコマンドを構築"""
        config = st.session_state.wizard_config
        parts = []
        
        # 基本コマンド
        if 'command' in config:
            parts.append(config['command'])
        
        # プロンプト
        if 'prompt' in config and config['prompt']:
            parts.append(f'"{config["prompt"]}"')
        
        # 分析フラグ
        if 'analysis' in config and config['analysis'] != "なし":
            parts.append(config['analysis'])
        
        # MCPサーバー
        if 'mcp' in config:
            parts.extend(config['mcp'])
        
        # 実行フラグ
        if 'execution' in config:
            parts.extend(config['execution'])
        
        # エージェント
        if 'agents' in config:
            parts.extend(config['agents'])
        
        # 動作モード
        if 'mode' in config and config['mode']:
            parts.append(config['mode'])
        
        return ' '.join(parts)