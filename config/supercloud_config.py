"""SuperClaudeコマンドの設定とペルソナ定義"""

# SuperClaudeの主要コマンド定義
SUPERCLOUD_COMMANDS = {
    "code": {
        "description": "コード生成・編集・レビューを実行",
        "supports_persona": True,
        "arguments": {
            "prompt": {
                "type": "textarea",
                "required": True,
                "placeholder": "コード生成の指示を入力してください",
                "flag": "--prompt"
            },
            "file": {
                "type": "file",
                "required": False,
                "placeholder": "編集対象ファイルパス",
                "flag": "--file"
            },
            "language": {
                "type": "select",
                "required": False,
                "options": ["python", "javascript", "typescript", "java", "cpp", "rust", "go"],
                "flag": "--language"
            }
        }
    },
    "chat": {
        "description": "対話形式でAIとチャット",
        "supports_persona": True,
        "arguments": {
            "message": {
                "type": "textarea",
                "required": True,
                "placeholder": "メッセージを入力してください",
                "flag": "--message"
            }
        }
    },
    "analyze": {
        "description": "ファイルやコードの分析",
        "supports_persona": True,
        "arguments": {
            "target": {
                "type": "file",
                "required": True,
                "placeholder": "分析対象ファイルパス",
                "flag": "--target"
            },
            "type": {
                "type": "select",
                "required": False,
                "options": ["code", "document", "data", "security"],
                "flag": "--type"
            }
        }
    },
    "refactor": {
        "description": "コードのリファクタリング",
        "supports_persona": True,
        "arguments": {
            "file": {
                "type": "file",
                "required": True,
                "placeholder": "リファクタリング対象ファイル",
                "flag": "--file"
            },
            "style": {
                "type": "select",
                "required": False,
                "options": ["clean", "performance", "readable", "modern"],
                "flag": "--style"
            }
        }
    },
    "test": {
        "description": "テストコードの生成",
        "supports_persona": True,
        "arguments": {
            "source": {
                "type": "file",
                "required": True,
                "placeholder": "テスト対象ソースファイル",
                "flag": "--source"
            },
            "framework": {
                "type": "select",
                "required": False,
                "options": ["pytest", "unittest", "jest", "mocha", "junit"],
                "flag": "--framework"
            }
        }
    },
    "document": {
        "description": "ドキュメントの生成・更新",
        "supports_persona": True,
        "arguments": {
            "source": {
                "type": "file",
                "required": True,
                "placeholder": "ドキュメント化対象ファイル",
                "flag": "--source"
            },
            "format": {
                "type": "select",
                "required": False,
                "options": ["markdown", "rst", "html", "latex"],
                "flag": "--format"
            }
        }
    },
    "optimize": {
        "description": "コードの最適化",
        "supports_persona": True,
        "arguments": {
            "file": {
                "type": "file",
                "required": True,
                "placeholder": "最適化対象ファイル",
                "flag": "--file"
            },
            "target": {
                "type": "select",
                "required": False,
                "options": ["speed", "memory", "size", "readability"],
                "flag": "--target"
            }
        }
    },
    "debug": {
        "description": "デバッグ支援とエラー解析",
        "supports_persona": True,
        "arguments": {
            "error": {
                "type": "textarea",
                "required": True,
                "placeholder": "エラーメッセージまたはログを貼り付け",
                "flag": "--error"
            },
            "context": {
                "type": "file",
                "required": False,
                "placeholder": "関連するソースファイル",
                "flag": "--context"
            }
        }
    }
}

# ペルソナ定義
PERSONAS = {
    "senior-developer": {
        "description": "シニア開発者 - 豊富な経験と最適化に重点",
        "expertise": ["アーキテクチャ", "パフォーマンス", "ベストプラクティス"]
    },
    "code-reviewer": {
        "description": "コードレビュアー - 品質とセキュリティに重点",
        "expertise": ["コード品質", "セキュリティ", "保守性"]
    },
    "teacher": {
        "description": "技術講師 - 教育的で分かりやすい説明",
        "expertise": ["説明", "学習", "基礎概念"]
    },
    "architect": {
        "description": "システムアーキテクト - 設計と構造に重点",
        "expertise": ["システム設計", "スケーラビリティ", "統合"]
    },
    "security-expert": {
        "description": "セキュリティ専門家 - セキュリティ重視",
        "expertise": ["脆弱性", "セキュリティ対策", "リスク評価"]
    },
    "full-stack": {
        "description": "フルスタック開発者 - フロントエンド・バックエンド両方",
        "expertise": ["Web開発", "API", "データベース", "フロントエンド"]
    },
    "devops": {
        "description": "DevOpsエンジニア - デプロイと運用に重点",
        "expertise": ["CI/CD", "インフラ", "監視", "自動化"]
    },
    "data-scientist": {
        "description": "データサイエンティスト - データ分析と機械学習",
        "expertise": ["データ分析", "機械学習", "統計", "可視化"]
    }
}

# 共通フラグ定義
COMMON_FLAGS = {
    "--verbose": {
        "description": "詳細な出力を表示",
        "has_value": False
    },
    "--output": {
        "description": "出力ファイルを指定",
        "has_value": True,
        "placeholder": "出力ファイルパス"
    },
    "--config": {
        "description": "設定ファイルを指定",
        "has_value": True,
        "placeholder": "設定ファイルパス"
    },
    "--format": {
        "description": "出力フォーマットを指定",
        "has_value": True,
        "placeholder": "json, yaml, text"
    },
    "--temperature": {
        "description": "AIの創造性レベル (0.0-1.0)",
        "has_value": True,
        "placeholder": "0.7"
    },
    "--max-tokens": {
        "description": "最大トークン数",
        "has_value": True,
        "placeholder": "4000"
    },
    "--model": {
        "description": "使用するモデルを指定",
        "has_value": True,
        "placeholder": "claude-3-opus, claude-3-sonnet"
    },
    "--interactive": {
        "description": "対話モードで実行",
        "has_value": False
    },
    "--dry-run": {
        "description": "実際には実行せずにプレビューのみ",
        "has_value": False
    },
    "--force": {
        "description": "確認なしで実行",
        "has_value": False
    }
}

# デフォルト設定
DEFAULT_SETTINGS = {
    "timeout": 300,  # 5分
    "max_history": 100,  # 履歴の最大保存数
    "auto_save_history": True,
    "syntax_highlight": True,
    "default_persona": "senior-developer",
    "default_temperature": 0.7,
    "default_max_tokens": 4000
}
