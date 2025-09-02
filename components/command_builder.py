import streamlit as st
from config.supercloud_config import SUPERCLOUD_COMMANDS, PERSONAS, COMMON_FLAGS

class CommandBuilder:
    """SuperClaudeコマンドを構築するためのインタラクティブUI"""
    
    def __init__(self):
        self.base_command = "claude"
    
    def render(self):
        """コマンドビルダーUIをレンダリングし、構築されたコマンドを返す"""
        
        st.subheader("🛠️ コマンド構築")
        
        # 基本コマンド選択
        selected_command = st.selectbox(
            "コマンドを選択",
            options=list(SUPERCLOUD_COMMANDS.keys()),
            format_func=lambda x: f"{x} - {SUPERCLOUD_COMMANDS[x]['description']}"
        )
        
        if not selected_command:
            return ""
        
        command_config = SUPERCLOUD_COMMANDS[selected_command]
        command_parts = [self.base_command, selected_command]
        
        # ペルソナ選択（適用可能な場合）
        if command_config.get('supports_persona', False):
            st.subheader("👤 ペルソナ選択")
            selected_persona = st.selectbox(
                "ペルソナを選択（オプション）",
                options=["なし"] + list(PERSONAS.keys()),
                format_func=lambda x: x if x == "なし" else f"{x} - {PERSONAS[x]['description']}"
            )
            
            if selected_persona != "なし":
                command_parts.extend(["--persona", selected_persona])
        
        # 共通フラグ
        st.subheader("🏳️ オプションフラグ")
        
        selected_flags = []
        for flag, flag_info in COMMON_FLAGS.items():
            if st.checkbox(f"{flag} - {flag_info['description']}", key=f"flag_{flag}"):
                if flag_info['has_value']:
                    flag_value = st.text_input(
                        f"{flag}の値",
                        placeholder=flag_info.get('placeholder', ''),
                        key=f"flag_value_{flag}"
                    )
                    if flag_value:
                        selected_flags.extend([flag, flag_value])
                else:
                    selected_flags.append(flag)
        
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
                        key=f"arg_{arg_name}"
                    )
                elif arg_info['type'] == 'file':
                    arg_value = st.text_input(
                        arg_label,
                        placeholder="ファイルパスを入力",
                        key=f"arg_{arg_name}"
                    )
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
        st.code(built_command, language='bash')
        
        return built_command if len(command_parts) > 2 else ""
