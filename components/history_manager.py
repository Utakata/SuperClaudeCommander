import streamlit as st
from datetime import datetime
import json

class HistoryManager:
    """コマンド履歴の管理と表示を行うコンポーネント"""
    
    def render(self, command_history):
        """履歴管理UIをレンダリングし、選択されたコマンドを返す"""
        
        st.header("📚 コマンド履歴")
        
        if not command_history:
            st.info("まだコマンドの実行履歴がありません")
            return None
        
        # 履歴のクリアボタン
        if st.button("🗑️ 履歴をクリア"):
            st.session_state.command_history = []
            st.success("履歴をクリアしました")
            st.rerun()
        
        # 履歴のエクスポート
        if st.button("💾 履歴をエクスポート"):
            history_json = json.dumps(command_history, ensure_ascii=False, indent=2)
            st.download_button(
                label="📁 JSONファイルとしてダウンロード",
                data=history_json,
                file_name=f"superclaud_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                mime="application/json"
            )
        
        st.divider()
        
        # 履歴リストの表示
        selected_command = None
        
        # 最新の履歴から表示（逆順）
        for i, entry in enumerate(reversed(command_history)):
            actual_index = len(command_history) - 1 - i
            
            # 実行成功/失敗のアイコン
            status_icon = "✅" if entry['success'] else "❌"
            
            # タイムスタンプの表示
            timestamp = entry['timestamp']
            
            # コマンドの短縮表示
            command_short = entry['command']
            if len(command_short) > 50:
                command_short = command_short[:47] + "..."
            
            # エクスパンダーで履歴項目を表示
            with st.expander(f"{status_icon} {timestamp} - {command_short}"):
                st.text(f"ディレクトリ: {entry['directory']}")
                st.code(entry['command'], language='bash')
                
                # 出力のプレビュー
                if entry['output']:
                    output_preview = entry['output'][:200]
                    if len(entry['output']) > 200:
                        output_preview += "..."
                    st.text_area("出力プレビュー", output_preview, height=100, disabled=True)
                
                # アクションボタン
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    if st.button("選択", key=f"select_{actual_index}"):
                        selected_command = entry
                
                with col2:
                    if st.button("詳細表示", key=f"detail_{actual_index}"):
                        st.session_state.selected_history_detail = entry
                
                with col3:
                    if st.button("削除", key=f"delete_{actual_index}"):
                        del st.session_state.command_history[actual_index]
                        st.success("履歴項目を削除しました")
                        st.rerun()
        
        # 詳細表示モーダル（選択された場合）
        if hasattr(st.session_state, 'selected_history_detail'):
            detail = st.session_state.selected_history_detail
            
            st.subheader("📋 詳細情報")
            
            col1, col2 = st.columns(2)
            with col1:
                st.text(f"実行時刻: {detail['timestamp']}")
                st.text(f"ディレクトリ: {detail['directory']}")
                st.text(f"実行結果: {'成功' if detail['success'] else '失敗'}")
            
            with col2:
                if st.button("閉じる"):
                    delattr(st.session_state, 'selected_history_detail')
                    st.rerun()
            
            st.text("実行コマンド:")
            st.code(detail['command'], language='bash')
            
            st.text("出力結果:")
            st.text_area("", detail['output'], height=300, disabled=True)
        
        return selected_command
