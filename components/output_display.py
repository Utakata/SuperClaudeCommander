import streamlit as st
from utils.syntax_highlighter import SyntaxHighlighter

class OutputDisplay:
    """コマンド実行結果の出力表示を管理するコンポーネント"""
    
    def __init__(self):
        self.syntax_highlighter = SyntaxHighlighter()
    
    def render(self, output, is_executing):
        """出力表示UIをレンダリング"""
        
        st.header("🖥️ コマンド出力")
        
        if is_executing:
            # 実行中の表示
            st.info("🔄 コマンドを実行中...")
            with st.spinner("処理中です..."):
                st.empty()
            return
        
        if not output:
            st.info("コマンドを実行すると、ここに結果が表示されます")
            return
        
        # 出力タイプの自動検出と表示オプション
        col1, col2, col3 = st.columns([2, 1, 1])
        
        with col1:
            st.subheader("出力結果")
        
        with col2:
            # 表示モード選択
            display_mode = st.selectbox(
                "表示モード",
                ["自動検出", "プレーンテキスト", "コード", "マークダウン", "JSON"],
                key="output_display_mode"
            )
        
        with col3:
            # ダウンロードボタン
            st.download_button(
                label="💾 出力をダウンロード",
                data=output,
                file_name="superclaud_output.txt",
                mime="text/plain"
            )
        
        # 出力の表示
        if display_mode == "自動検出":
            self._render_auto_detected(output)
        elif display_mode == "プレーンテキスト":
            self._render_plain_text(output)
        elif display_mode == "コード":
            self._render_code(output)
        elif display_mode == "マークダウン":
            self._render_markdown(output)
        elif display_mode == "JSON":
            self._render_json(output)
    
    def _render_auto_detected(self, output):
        """出力内容を自動検出して適切に表示"""
        
        # JSONかどうかチェック
        if self.syntax_highlighter.is_json(output):
            st.subheader("📊 JSON出力")
            highlighted_json = self.syntax_highlighter.highlight_json(output)
            st.markdown(highlighted_json, unsafe_allow_html=True)
            return
        
        # マークダウンかどうかチェック
        if self.syntax_highlighter.is_markdown(output):
            st.subheader("📝 マークダウン出力")
            st.markdown(output)
            return
        
        # コードかどうかチェック
        detected_language = self.syntax_highlighter.detect_code_language(output)
        if detected_language:
            st.subheader(f"💻 コード出力 ({detected_language})")
            highlighted_code = self.syntax_highlighter.highlight_code(output, detected_language)
            st.markdown(highlighted_code, unsafe_allow_html=True)
            return
        
        # デフォルト：プレーンテキスト
        self._render_plain_text(output)
    
    def _render_plain_text(self, output):
        """プレーンテキストとして表示"""
        st.text_area("", output, height=400, disabled=True)
    
    def _render_code(self, output):
        """コードとして表示（言語選択あり）"""
        language = st.selectbox(
            "言語を選択",
            ["text", "python", "javascript", "bash", "sql", "html", "css", "json", "xml"],
            key="code_language_select"
        )
        
        if language == "text":
            st.code(output)
        else:
            highlighted_code = self.syntax_highlighter.highlight_code(output, language)
            st.markdown(highlighted_code, unsafe_allow_html=True)
    
    def _render_markdown(self, output):
        """マークダウンとして表示"""
        try:
            st.markdown(output)
        except Exception as e:
            st.error(f"マークダウンの解析でエラーが発生しました: {str(e)}")
            self._render_plain_text(output)
    
    def _render_json(self, output):
        """JSONとして表示"""
        try:
            highlighted_json = self.syntax_highlighter.highlight_json(output)
            st.markdown(highlighted_json, unsafe_allow_html=True)
        except Exception as e:
            st.error(f"JSONの解析でエラーが発生しました: {str(e)}")
            self._render_plain_text(output)
