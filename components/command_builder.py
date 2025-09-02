import streamlit as st
from config.superclaude_config import (
    SUPERCLAUDE_COMMANDS, 
    AGENTS, 
    BEHAVIORAL_MODES,
    CONTROL_FLAGS,
    COMMAND_CATEGORIES
)

class CommandBuilder:
    """SuperClaudeコマンドを構築するためのインタラクティブUI"""
    
    def __init__(self):
        self.base_command = "superclaude"
    
    def render(self):
        """コマンドビルダーUIをレンダリングし、構築されたコマンドを返す"""
        
        st.subheader("🛠️ コマンド構築")
        
        # カテゴリーでフィルタリング
        categories = list(set(cmd['category'] for cmd in SUPERCLAUDE_COMMANDS.values()))
        selected_category = st.selectbox(
            "カテゴリー",
            ["すべて"] + categories,
            format_func=lambda x: x if x == "すべて" else f"{COMMAND_CATEGORIES.get(x, [x, ''])[1]} {x}"
        )
        
        # カテゴリーに基づいてコマンドをフィルタ
        if selected_category == "すべて":
            available_commands = list(SUPERCLAUDE_COMMANDS.keys())
        else:
            available_commands = [cmd for cmd, info in SUPERCLAUDE_COMMANDS.items() 
                                 if info['category'] == selected_category]
        
        # 基本コマンド選択
        selected_command = st.selectbox(
            "コマンドを選択",
            options=available_commands,
            format_func=lambda x: f"{x} - {SUPERCLAUDE_COMMANDS[x]['description']}"
        )
        
        if not selected_command:
            return ""
        
        command_config = SUPERCLAUDE_COMMANDS[selected_command]
        command_parts = [self.base_command, selected_command]
        
        # 変数の初期化
        selected_agent = "なし"
        selected_mode = None
        
        # エージェント選択（適用可能な場合）
        if command_config.get('supports_persona', False):
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("🤖 エージェント選択")
                selected_agent = st.selectbox(
                    "専門エージェント",
                    options=["なし"] + list(AGENTS.keys()),
                    format_func=lambda x: x if x == "なし" else f"{AGENTS[x]['icon']} {AGENTS[x]['name']}"
                )
                
                if selected_agent != "なし":
                    command_parts.extend(["--agent", selected_agent])
            
            with col2:
                st.subheader("🎯 動作モード")
                selected_mode = st.selectbox(
                    "実行モード",
                    options=list(BEHAVIORAL_MODES.keys()),
                    format_func=lambda x: f"{BEHAVIORAL_MODES[x]['icon']} {BEHAVIORAL_MODES[x]['name']}"
                )
                
                if selected_mode:
                    command_parts.extend(["--mode", selected_mode])
        
        # コントロールフラグ
        st.subheader("🚩 コントロールフラグ")
        
        # フラグをカテゴリー別に整理
        flag_categories = {}
        for flag, flag_info in CONTROL_FLAGS.items():
            category = flag_info.get('category', 'other')
            if category not in flag_categories:
                flag_categories[category] = []
            flag_categories[category].append((flag, flag_info))
        
        selected_flags = []
        
        # カテゴリー別にフラグを表示
        for category, flags in flag_categories.items():
            with st.expander(f"📌 {category.upper()} フラグ", expanded=False):
                for flag, flag_info in flags:
                    col1, col2 = st.columns([1, 2])
                    
                    with col1:
                        if st.checkbox(f"{flag}", key=f"flag_{flag}"):
                            if flag_info['has_value']:
                                with col2:
                                    flag_value = st.text_input(
                                        f"値",
                                        placeholder=flag_info.get('placeholder', ''),
                                        key=f"flag_value_{flag}"
                                    )
                                    if flag_value:
                                        selected_flags.extend([flag, flag_value])
                            else:
                                selected_flags.append(flag)
                    
                    with col2:
                        st.caption(flag_info['description'])
        
        command_parts.extend(selected_flags)
        
        # コマンド固有の引数
        if command_config.get('arguments'):
            st.subheader("📝 コマンド引数")
            
            for arg_name, arg_info in command_config['arguments'].items():
                if arg_info['required']:
                    arg_label = f"{arg_name} (必須)"
                else:
                    arg_label = f"{arg_name} (オプション)"
                
                if arg_info['type'] == 'text':
                    arg_value = st.text_input(
                        arg_label,
                        placeholder=arg_info.get('placeholder', ''),
                        key=f"arg_{arg_name}"
                    )
                elif arg_info['type'] == 'textarea':
                    arg_value = st.text_area(
                        arg_label,
                        placeholder=arg_info.get('placeholder', ''),
                        height=100,
                        key=f"arg_{arg_name}"
                    )
                elif arg_info['type'] == 'file':
                    col1, col2 = st.columns([3, 1])
                    with col1:
                        arg_value = st.text_input(
                            arg_label,
                            placeholder="ファイルパスを入力",
                            key=f"arg_{arg_name}"
                        )
                    with col2:
                        if st.button("📁", key=f"browse_{arg_name}"):
                            st.info("ファイルブラウザは今後実装予定")
                elif arg_info['type'] == 'select':
                    arg_value = st.selectbox(
                        arg_label,
                        options=arg_info.get('options', []),
                        key=f"arg_{arg_name}"
                    )
                else:
                    arg_value = st.text_input(
                        arg_label,
                        key=f"arg_{arg_name}"
                    )
                
                if arg_value:
                    if arg_info.get('flag'):
                        command_parts.extend([arg_info['flag'], arg_value])
                    else:
                        command_parts.append(arg_value)
                elif arg_info['required']:
                    st.warning(f"{arg_name}は必須項目です")
        
        # 構築されたコマンドのプレビュー
        built_command = " ".join(command_parts)
        
        st.subheader("👁️ コマンドプレビュー")
        
        # コマンドの色分け表示
        if built_command:
            # コマンドを見やすく表示
            st.code(built_command, language='bash')
            
            # コマンドの説明
            with st.expander("📖 コマンドの詳細"):
                st.write(f"**基本コマンド:** {selected_command}")
                st.write(f"**説明:** {command_config['description']}")
                
                if selected_agent != "なし":
                    agent_info = AGENTS[selected_agent]
                    st.write(f"**エージェント:** {agent_info['icon']} {agent_info['name']}")
                    st.write(f"  - 専門分野: {', '.join(agent_info['expertise'])}")
                
                if selected_mode:
                    mode_info = BEHAVIORAL_MODES[selected_mode]
                    st.write(f"**動作モード:** {mode_info['icon']} {mode_info['name']}")
                    st.write(f"  - 特徴: {', '.join(mode_info['characteristics'])}")
        
        return built_command if len(command_parts) > 2 else ""
