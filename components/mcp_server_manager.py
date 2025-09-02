"""MCPサーバー統合管理コンポーネント"""

import streamlit as st
from config.superclaude_config import MCP_SERVERS

class MCPServerManager:
    """MCPサーバーの設定と管理"""
    
    def render(self):
        """MCPサーバー管理UIをレンダリング"""
        st.header("🔌 MCP サーバー統合")
        
        # 統合状態の概要
        enabled_count = sum(1 for server in MCP_SERVERS.values() if server['config'].get('enabled', False))
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("利用可能なサーバー", len(MCP_SERVERS))
        with col2:
            st.metric("有効なサーバー", enabled_count)
        with col3:
            st.metric("統合準備完了", f"{(enabled_count/len(MCP_SERVERS)*100):.0f}%")
        
        st.divider()
        
        # 各MCPサーバーの設定
        for server_id, server_info in MCP_SERVERS.items():
            with st.expander(f"{server_info['icon']} {server_info['name']} - {server_info['description']}"):
                
                # サーバー情報
                st.write(f"**機能:**")
                for capability in server_info['capabilities']:
                    st.write(f"• {capability}")
                
                # 設定セクション
                st.subheader("⚙️ 設定")
                
                col1, col2 = st.columns([1, 3])
                
                with col1:
                    enabled = st.checkbox(
                        "有効化",
                        value=server_info['config'].get('enabled', False),
                        key=f"mcp_{server_id}_enabled"
                    )
                
                with col2:
                    if enabled:
                        if server_id == "filesystem":
                            # ファイルシステムサーバーの特別な設定
                            base_path = st.text_input(
                                "ベースパス",
                                value=server_info['config'].get('base_path', './'),
                                key=f"mcp_{server_id}_path"
                            )
                        else:
                            # その他のサーバーの共通設定
                            endpoint = st.text_input(
                                "エンドポイント",
                                value=server_info['config'].get('endpoint', ''),
                                placeholder="https://api.example.com",
                                key=f"mcp_{server_id}_endpoint"
                            )
                            
                            api_key = st.text_input(
                                "APIキー",
                                value=server_info['config'].get('api_key', ''),
                                type="password",
                                placeholder="your-api-key",
                                key=f"mcp_{server_id}_apikey"
                            )
                
                # テスト接続ボタン
                if enabled and server_id != "filesystem":
                    if st.button(f"🔗 接続テスト", key=f"mcp_{server_id}_test"):
                        with st.spinner("接続テスト中..."):
                            # 実際の接続テストロジックはここに実装
                            st.info(f"{server_info['name']}への接続テスト機能は今後実装予定です")
        
        # 統合ステータス
        st.divider()
        st.subheader("📊 統合ステータス")
        
        status_data = []
        for server_id, server_info in MCP_SERVERS.items():
            status = "🟢 有効" if server_info['config'].get('enabled', False) else "⚫ 無効"
            status_data.append({
                "サーバー": f"{server_info['icon']} {server_info['name']}",
                "状態": status,
                "説明": server_info['description']
            })
        
        for item in status_data:
            col1, col2, col3 = st.columns([2, 1, 3])
            with col1:
                st.text(item["サーバー"])
            with col2:
                st.text(item["状態"])
            with col3:
                st.text(item["説明"])