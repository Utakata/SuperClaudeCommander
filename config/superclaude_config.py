"""SuperClaude Framework Configuration - Version 4.0.8
完全なコマンド、エージェント、モード、MCP統合を含む
"""

import os
from pathlib import Path

# Windows互換性のためのパス処理
def normalize_path(path):
    """Windows/Unix両方で動作するパス正規化"""
    return str(Path(path).resolve())

# SuperClaude コマンド定義 (22 Commands)
SUPERCLAUDE_COMMANDS = {
    "/code": {
        "description": "コード生成・編集・レビュー",
        "supports_persona": True,
        "category": "Development",
        "arguments": {
            "prompt": {"type": "textarea", "required": True, "placeholder": "コード生成の指示"},
            "file": {"type": "file", "required": False, "placeholder": "編集対象ファイル"},
            "language": {"type": "select", "required": False, "options": ["python", "javascript", "typescript", "java", "cpp", "rust", "go"]}
        }
    },
    "/chat": {
        "description": "対話形式でAIとチャット",
        "supports_persona": True,
        "category": "Communication",
        "arguments": {
            "message": {"type": "textarea", "required": True, "placeholder": "メッセージ"}
        }
    },
    "/analyze": {
        "description": "コード分析とレビュー",
        "supports_persona": True,
        "category": "Analysis",
        "arguments": {
            "target": {"type": "file", "required": True, "placeholder": "分析対象"},
            "type": {"type": "select", "required": False, "options": ["code", "security", "performance", "quality"]}
        }
    },
    "/refactor": {
        "description": "コードリファクタリング",
        "supports_persona": True,
        "category": "Development",
        "arguments": {
            "file": {"type": "file", "required": True, "placeholder": "リファクタリング対象"},
            "style": {"type": "select", "required": False, "options": ["clean", "performance", "readable", "modern"]}
        }
    },
    "/test": {
        "description": "テストコード生成",
        "supports_persona": True,
        "category": "Testing",
        "arguments": {
            "source": {"type": "file", "required": True, "placeholder": "テスト対象"},
            "framework": {"type": "select", "required": False, "options": ["pytest", "unittest", "jest", "mocha", "junit"]}
        }
    },
    "/document": {
        "description": "ドキュメント生成",
        "supports_persona": True,
        "category": "Documentation",
        "arguments": {
            "source": {"type": "file", "required": True, "placeholder": "ドキュメント化対象"},
            "format": {"type": "select", "required": False, "options": ["markdown", "rst", "html", "latex"]}
        }
    },
    "/optimize": {
        "description": "コード最適化",
        "supports_persona": True,
        "category": "Performance",
        "arguments": {
            "file": {"type": "file", "required": True, "placeholder": "最適化対象"},
            "target": {"type": "select", "required": False, "options": ["speed", "memory", "size", "readability"]}
        }
    },
    "/debug": {
        "description": "デバッグ支援",
        "supports_persona": True,
        "category": "Debugging",
        "arguments": {
            "error": {"type": "textarea", "required": True, "placeholder": "エラーメッセージ"},
            "context": {"type": "file", "required": False, "placeholder": "関連ファイル"}
        }
    },
    "/review": {
        "description": "コードレビュー実行",
        "supports_persona": True,
        "category": "Quality",
        "arguments": {
            "file": {"type": "file", "required": True, "placeholder": "レビュー対象"},
            "focus": {"type": "select", "required": False, "options": ["security", "performance", "style", "all"]}
        }
    },
    "/explain": {
        "description": "コード説明・解説",
        "supports_persona": True,
        "category": "Learning",
        "arguments": {
            "code": {"type": "textarea", "required": True, "placeholder": "説明対象コード"},
            "level": {"type": "select", "required": False, "options": ["beginner", "intermediate", "expert"]}
        }
    },
    "/convert": {
        "description": "言語・フォーマット変換",
        "supports_persona": True,
        "category": "Transformation",
        "arguments": {
            "source": {"type": "file", "required": True, "placeholder": "変換元"},
            "target": {"type": "select", "required": True, "options": ["python", "javascript", "java", "cpp", "json", "yaml"]}
        }
    },
    "/security": {
        "description": "セキュリティ監査",
        "supports_persona": True,
        "category": "Security",
        "arguments": {
            "target": {"type": "file", "required": True, "placeholder": "監査対象"},
            "depth": {"type": "select", "required": False, "options": ["basic", "standard", "deep"]}
        }
    },
    "/architect": {
        "description": "アーキテクチャ設計",
        "supports_persona": True,
        "category": "Architecture",
        "arguments": {
            "requirements": {"type": "textarea", "required": True, "placeholder": "要件"},
            "pattern": {"type": "select", "required": False, "options": ["mvc", "microservice", "serverless", "monolithic"]}
        }
    },
    "/api": {
        "description": "API設計・生成",
        "supports_persona": True,
        "category": "API",
        "arguments": {
            "spec": {"type": "textarea", "required": True, "placeholder": "API仕様"},
            "format": {"type": "select", "required": False, "options": ["openapi", "graphql", "rest", "grpc"]}
        }
    },
    "/database": {
        "description": "データベース設計",
        "supports_persona": True,
        "category": "Database",
        "arguments": {
            "schema": {"type": "textarea", "required": True, "placeholder": "スキーマ要件"},
            "type": {"type": "select", "required": False, "options": ["sql", "nosql", "graph", "timeseries"]}
        }
    },
    "/deploy": {
        "description": "デプロイメント設定",
        "supports_persona": True,
        "category": "DevOps",
        "arguments": {
            "target": {"type": "select", "required": True, "options": ["docker", "kubernetes", "aws", "gcp", "azure"]},
            "config": {"type": "file", "required": False, "placeholder": "設定ファイル"}
        }
    },
    "/monitor": {
        "description": "監視・ロギング設定",
        "supports_persona": True,
        "category": "Operations",
        "arguments": {
            "type": {"type": "select", "required": True, "options": ["metrics", "logs", "traces", "alerts"]},
            "platform": {"type": "select", "required": False, "options": ["prometheus", "grafana", "elk", "datadog"]}
        }
    },
    "/migrate": {
        "description": "コード・データ移行",
        "supports_persona": True,
        "category": "Migration",
        "arguments": {
            "source": {"type": "file", "required": True, "placeholder": "移行元"},
            "target": {"type": "text", "required": True, "placeholder": "移行先"}
        }
    },
    "/benchmark": {
        "description": "パフォーマンス測定",
        "supports_persona": True,
        "category": "Performance",
        "arguments": {
            "target": {"type": "file", "required": True, "placeholder": "測定対象"},
            "metrics": {"type": "select", "required": False, "options": ["time", "memory", "cpu", "all"]}
        }
    },
    "/generate": {
        "description": "コンポーネント生成",
        "supports_persona": True,
        "category": "Generation",
        "arguments": {
            "type": {"type": "select", "required": True, "options": ["component", "model", "controller", "service"]},
            "spec": {"type": "textarea", "required": True, "placeholder": "仕様"}
        }
    },
    "/integrate": {
        "description": "サービス統合",
        "supports_persona": True,
        "category": "Integration",
        "arguments": {
            "service": {"type": "text", "required": True, "placeholder": "統合サービス"},
            "method": {"type": "select", "required": False, "options": ["webhook", "api", "event", "polling"]}
        }
    },
    "/validate": {
        "description": "入力検証・スキーマ検証",
        "supports_persona": True,
        "category": "Validation",
        "arguments": {
            "data": {"type": "textarea", "required": True, "placeholder": "検証対象データ"},
            "schema": {"type": "file", "required": False, "placeholder": "スキーマファイル"}
        }
    }
}

# エージェント定義 (14 Specialized Agents)
AGENTS = {
    "senior-developer": {
        "name": "シニア開発者",
        "description": "豊富な経験とベストプラクティス",
        "expertise": ["アーキテクチャ", "パフォーマンス", "コード品質"],
        "icon": "👨‍💻"
    },
    "code-reviewer": {
        "name": "コードレビュアー",
        "description": "品質とセキュリティに特化",
        "expertise": ["コード品質", "セキュリティ", "保守性"],
        "icon": "🔍"
    },
    "architect": {
        "name": "システムアーキテクト",
        "description": "設計と構造の専門家",
        "expertise": ["システム設計", "スケーラビリティ", "統合"],
        "icon": "🏗️"
    },
    "security-expert": {
        "name": "セキュリティ専門家",
        "description": "脆弱性とリスク評価",
        "expertise": ["脆弱性分析", "セキュリティ対策", "監査"],
        "icon": "🔒"
    },
    "devops-engineer": {
        "name": "DevOpsエンジニア",
        "description": "デプロイと運用の専門家",
        "expertise": ["CI/CD", "インフラ", "監視", "自動化"],
        "icon": "🚀"
    },
    "full-stack": {
        "name": "フルスタック開発者",
        "description": "フロントエンドとバックエンド",
        "expertise": ["Web開発", "API", "データベース", "UI/UX"],
        "icon": "🌐"
    },
    "data-scientist": {
        "name": "データサイエンティスト",
        "description": "データ分析と機械学習",
        "expertise": ["データ分析", "機械学習", "統計", "可視化"],
        "icon": "📊"
    },
    "ai-engineer": {
        "name": "AIエンジニア",
        "description": "AI/ML実装の専門家",
        "expertise": ["深層学習", "NLP", "コンピュータビジョン", "MLOps"],
        "icon": "🤖"
    },
    "cloud-architect": {
        "name": "クラウドアーキテクト",
        "description": "クラウドインフラとサービス",
        "expertise": ["AWS", "GCP", "Azure", "マイクロサービス"],
        "icon": "☁️"
    },
    "database-admin": {
        "name": "データベース管理者",
        "description": "データベース設計と最適化",
        "expertise": ["SQL", "NoSQL", "パフォーマンス", "バックアップ"],
        "icon": "🗄️"
    },
    "qa-engineer": {
        "name": "QAエンジニア",
        "description": "品質保証とテスト",
        "expertise": ["テスト戦略", "自動化", "品質メトリクス"],
        "icon": "✅"
    },
    "technical-writer": {
        "name": "テクニカルライター",
        "description": "技術文書作成",
        "expertise": ["ドキュメント", "API文書", "チュートリアル"],
        "icon": "📝"
    },
    "ui-ux-designer": {
        "name": "UI/UXデザイナー",
        "description": "ユーザー体験設計",
        "expertise": ["インターフェース設計", "ユーザビリティ", "プロトタイプ"],
        "icon": "🎨"
    },
    "blockchain-developer": {
        "name": "ブロックチェーン開発者",
        "description": "分散型アプリケーション",
        "expertise": ["スマートコントラクト", "DeFi", "Web3", "暗号化"],
        "icon": "⛓️"
    }
}

# 動作モード (6 Behavioral Modes)
BEHAVIORAL_MODES = {
    "focused": {
        "name": "集中モード",
        "description": "単一タスクに深く集中",
        "characteristics": ["深い分析", "詳細な実装", "最適化重視"],
        "icon": "🎯"
    },
    "exploratory": {
        "name": "探索モード",
        "description": "幅広い選択肢を検討",
        "characteristics": ["複数の解決策", "実験的アプローチ", "創造的思考"],
        "icon": "🔍"
    },
    "educational": {
        "name": "教育モード",
        "description": "学習と理解を重視",
        "characteristics": ["詳細な説明", "段階的学習", "例示重視"],
        "icon": "📚"
    },
    "rapid": {
        "name": "高速モード",
        "description": "素早い実装と結果",
        "characteristics": ["迅速な対応", "実用性重視", "MVP思考"],
        "icon": "⚡"
    },
    "collaborative": {
        "name": "協調モード",
        "description": "チーム作業とコミュニケーション",
        "characteristics": ["フィードバック重視", "段階的確認", "透明性"],
        "icon": "🤝"
    },
    "analytical": {
        "name": "分析モード",
        "description": "データと根拠に基づく判断",
        "characteristics": ["データ駆動", "メトリクス重視", "比較分析"],
        "icon": "📈"
    }
}

# MCPサーバー統合 (6 MCP Servers)
MCP_SERVERS = {
    "context7": {
        "name": "Context7",
        "description": "ドキュメント検索とコンテキスト管理",
        "capabilities": ["ドキュメント検索", "コンテキスト追跡", "知識ベース"],
        "icon": "📚",
        "config": {
            "enabled": False,
            "endpoint": "",
            "api_key": ""
        }
    },
    "sequential": {
        "name": "Sequential",
        "description": "順次処理と分析",
        "capabilities": ["ステップ実行", "パイプライン", "ワークフロー"],
        "icon": "🔄",
        "config": {
            "enabled": False,
            "endpoint": "",
            "api_key": ""
        }
    },
    "magic": {
        "name": "Magic",
        "description": "UI生成とインターフェース構築",
        "capabilities": ["UI生成", "コンポーネント作成", "レイアウト"],
        "icon": "✨",
        "config": {
            "enabled": False,
            "endpoint": "",
            "api_key": ""
        }
    },
    "playwright": {
        "name": "Playwright",
        "description": "ブラウザ自動化とテスト",
        "capabilities": ["E2Eテスト", "ブラウザ操作", "スクリーンショット"],
        "icon": "🎭",
        "config": {
            "enabled": False,
            "endpoint": "",
            "api_key": ""
        }
    },
    "puppeteer": {
        "name": "Puppeteer",
        "description": "ヘッドレスブラウザ制御",
        "capabilities": ["スクレイピング", "PDF生成", "自動化"],
        "icon": "🎪",
        "config": {
            "enabled": False,
            "endpoint": "",
            "api_key": ""
        }
    },
    "filesystem": {
        "name": "FileSystem",
        "description": "ファイルシステム操作",
        "capabilities": ["ファイル操作", "ディレクトリ管理", "監視"],
        "icon": "📁",
        "config": {
            "enabled": True,
            "base_path": normalize_path("./")
        }
    }
}

# フラグ定義 (Control Flags)
CONTROL_FLAGS = {
    "--verbose": {
        "description": "詳細な出力を表示",
        "short": "-v",
        "has_value": False,
        "category": "output"
    },
    "--quiet": {
        "description": "最小限の出力",
        "short": "-q",
        "has_value": False,
        "category": "output"
    },
    "--output": {
        "description": "出力ファイルを指定",
        "short": "-o",
        "has_value": True,
        "placeholder": "出力ファイルパス",
        "category": "io"
    },
    "--config": {
        "description": "設定ファイルを指定",
        "short": "-c",
        "has_value": True,
        "placeholder": "設定ファイルパス",
        "category": "config"
    },
    "--format": {
        "description": "出力フォーマット",
        "short": "-f",
        "has_value": True,
        "placeholder": "json|yaml|text|markdown",
        "category": "output"
    },
    "--temperature": {
        "description": "AIの創造性レベル (0.0-1.0)",
        "short": "-t",
        "has_value": True,
        "placeholder": "0.7",
        "category": "ai"
    },
    "--max-tokens": {
        "description": "最大トークン数",
        "short": "-m",
        "has_value": True,
        "placeholder": "4000",
        "category": "ai"
    },
    "--model": {
        "description": "使用するモデル",
        "has_value": True,
        "placeholder": "claude-3-opus|claude-3-sonnet",
        "category": "ai"
    },
    "--interactive": {
        "description": "対話モードで実行",
        "short": "-i",
        "has_value": False,
        "category": "mode"
    },
    "--dry-run": {
        "description": "実際には実行せずプレビュー",
        "has_value": False,
        "category": "mode"
    },
    "--force": {
        "description": "確認なしで実行",
        "has_value": False,
        "category": "mode"
    },
    "--no-cache": {
        "description": "キャッシュを使用しない",
        "has_value": False,
        "category": "performance"
    },
    "--parallel": {
        "description": "並列処理を有効化",
        "short": "-p",
        "has_value": True,
        "placeholder": "スレッド数",
        "category": "performance"
    },
    "--timeout": {
        "description": "タイムアウト時間（秒）",
        "has_value": True,
        "placeholder": "300",
        "category": "performance"
    },
    "--profile": {
        "description": "プロファイル選択",
        "has_value": True,
        "placeholder": "default|development|production",
        "category": "config"
    },
    "--log-level": {
        "description": "ログレベル",
        "has_value": True,
        "placeholder": "debug|info|warning|error",
        "category": "debug"
    },
    "--debug": {
        "description": "デバッグモード",
        "short": "-d",
        "has_value": False,
        "category": "debug"
    }
}

# セッション管理設定
SESSION_CONFIG = {
    "auto_save": True,
    "save_interval": 300,  # 5分ごと
    "max_history": 1000,
    "session_dir": normalize_path("./sessions"),
    "export_formats": ["json", "yaml", "markdown"],
    "compression": True
}

# システム設定
SYSTEM_CONFIG = {
    "version": "4.0.8",
    "framework_name": "SuperClaude Framework",
    "timeout": 300,  # 5分
    "max_history": 100,
    "auto_save_history": True,
    "syntax_highlight": True,
    "default_agent": "senior-developer",
    "default_mode": "focused",
    "default_temperature": 0.7,
    "default_max_tokens": 4000,
    "windows_support": True,
    "cross_platform": True
}

# カテゴリー定義
COMMAND_CATEGORIES = {
    "Development": ["コード開発", "🔧"],
    "Analysis": ["分析・レビュー", "📊"],
    "Testing": ["テスト・品質", "✅"],
    "Documentation": ["ドキュメント", "📝"],
    "Performance": ["パフォーマンス", "⚡"],
    "Security": ["セキュリティ", "🔒"],
    "Architecture": ["設計・構造", "🏗️"],
    "DevOps": ["運用・配備", "🚀"],
    "Database": ["データ管理", "🗄️"],
    "Integration": ["統合・連携", "🔗"],
    "Learning": ["学習・説明", "📚"],
    "Migration": ["移行・変換", "🔄"]
}

# 統計情報
FRAMEWORK_STATS = {
    "total_commands": len(SUPERCLAUDE_COMMANDS),
    "total_agents": len(AGENTS),
    "total_modes": len(BEHAVIORAL_MODES),
    "total_mcp_servers": len(MCP_SERVERS),
    "total_flags": len(CONTROL_FLAGS),
    "version": SYSTEM_CONFIG["version"]
}