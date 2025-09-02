"""SuperClaude Framework v4.0.8 Complete Configuration
22 Commands, 14 Agents, 6 Behavioral Modes, Complete Flags
"""

# 22 SuperClaude Commands (公式)
SUPERCLAUDE_COMMANDS = {
    "/sc:brainstorm": {
        "name": "ブレインストーミング",
        "description": "プロジェクト発見と要件探索",
        "icon": "🧠",
        "category": "discovery",
        "syntax": '/sc:brainstorm "your idea" [--strategy systematic|creative]',
        "flags": ["--strategy"],
        "mcp_servers": ["sequential-thinking"]
    },
    "/sc:implement": {
        "name": "実装",
        "description": "フルスタック機能実装",
        "icon": "🛠️",
        "category": "development",
        "syntax": '/sc:implement "feature" [--type frontend|backend|fullstack] [--focus security|performance]',
        "flags": ["--type", "--focus"],
        "mcp_servers": ["context7", "magic"]
    },
    "/sc:analyze": {
        "name": "分析",
        "description": "包括的コード分析",
        "icon": "🔍",
        "category": "analysis",
        "syntax": '/sc:analyze [path] [--focus quality|security|performance|architecture]',
        "flags": ["--focus", "--depth", "--format"],
        "mcp_servers": ["sequential-thinking", "serena"]
    },
    "/sc:business-panel": {
        "name": "ビジネスパネル",
        "description": "9名の専門家による戦略分析",
        "icon": "💼",
        "category": "strategy",
        "syntax": '/sc:business-panel "content" [--mode discussion|debate|socratic] [--experts "name1,name2"]',
        "flags": ["--mode", "--experts"],
        "mcp_servers": ["sequential-thinking"]
    },
    "/sc:troubleshoot": {
        "name": "トラブルシュート",
        "description": "体系的問題診断",
        "icon": "🔧",
        "category": "debugging",
        "syntax": '/sc:troubleshoot "issue" [--type build|runtime|performance]',
        "flags": ["--type", "--trace", "--fix"],
        "mcp_servers": ["sequential-thinking", "serena"]
    },
    "/sc:test": {
        "name": "テスト",
        "description": "包括的テストとカバレッジ",
        "icon": "🧪",
        "category": "quality",
        "syntax": '/sc:test [--type unit|integration|e2e] [--coverage] [--fix]',
        "flags": ["--type", "--coverage", "--fix", "--watch"],
        "mcp_servers": ["playwright"]
    },
    "/sc:improve": {
        "name": "改善",
        "description": "コード最適化と改善",
        "icon": "✨",
        "category": "enhancement",
        "syntax": '/sc:improve [path] [--focus maintainability|readability|reusability]',
        "flags": ["--type", "--safe", "--interactive", "--preview"],
        "mcp_servers": ["morphllm-fast-apply"]
    },
    "/sc:build": {
        "name": "ビルド",
        "description": "ビルドプロセス管理",
        "icon": "🏗️",
        "category": "development",
        "syntax": '/sc:build [--type dev|prod|test] [--clean] [--optimize]',
        "flags": ["--type", "--clean", "--optimize", "--verbose"],
        "mcp_servers": []
    },
    "/sc:design": {
        "name": "設計",
        "description": "システム設計とアーキテクチャ",
        "icon": "📐",
        "category": "architecture",
        "syntax": '/sc:design [--type architecture|api|component|database] [--format diagram|spec|code]',
        "flags": ["--type", "--format"],
        "mcp_servers": ["sequential-thinking"]
    },
    "/sc:explain": {
        "name": "説明",
        "description": "コード説明とドキュメント化",
        "icon": "💡",
        "category": "documentation",
        "syntax": '/sc:explain [--level basic|intermediate|advanced] [--format text|examples|interactive]',
        "flags": ["--level", "--format", "--context"],
        "mcp_servers": ["context7"]
    },
    "/sc:task": {
        "name": "タスク管理",
        "description": "タスク管理と実行",
        "icon": "📋",
        "category": "management",
        "syntax": '/sc:task [--strategy systematic|agile|enterprise] [--parallel] [--delegate]',
        "flags": ["--strategy", "--parallel", "--delegate"],
        "mcp_servers": ["serena"]
    },
    "/sc:workflow": {
        "name": "ワークフロー",
        "description": "ワークフロー自動化",
        "icon": "🔄",
        "category": "automation",
        "syntax": '/sc:workflow [--strategy systematic|agile|enterprise] [--depth shallow|normal|deep]',
        "flags": ["--strategy", "--depth", "--parallel"],
        "mcp_servers": ["serena"]
    },
    "/sc:cleanup": {
        "name": "クリーンアップ",
        "description": "コード整理とクリーンアップ",
        "icon": "🧹",
        "category": "maintenance",
        "syntax": '/sc:cleanup [--type code|imports|files|all] [--safe|--aggressive]',
        "flags": ["--type", "--safe", "--aggressive", "--interactive", "--preview"],
        "mcp_servers": ["morphllm-fast-apply"]
    },
    "/sc:estimate": {
        "name": "見積もり",
        "description": "時間・工数見積もり",
        "icon": "⏱️",
        "category": "planning",
        "syntax": '/sc:estimate [--type time|effort|complexity] [--unit hours|days|weeks]',
        "flags": ["--type", "--unit", "--breakdown"],
        "mcp_servers": []
    },
    "/sc:index": {
        "name": "インデックス",
        "description": "ドキュメントインデックス作成",
        "icon": "🗂️",
        "category": "documentation",
        "syntax": '/sc:index [--type docs|api|structure|readme] [--format md|json|yaml]',
        "flags": ["--type", "--format"],
        "mcp_servers": []
    },
    "/sc:reflect": {
        "name": "振り返り",
        "description": "セッション振り返り",
        "icon": "🤔",
        "category": "review",
        "syntax": '/sc:reflect [--type task|session|completion] [--analyze] [--validate]',
        "flags": ["--type", "--analyze", "--validate"],
        "mcp_servers": []
    },
    "/sc:spawn": {
        "name": "スポーン",
        "description": "サブエージェント調整",
        "icon": "👥",
        "category": "coordination",
        "syntax": '/sc:spawn [--strategy sequential|parallel|adaptive] [--depth normal|deep]',
        "flags": ["--strategy", "--depth"],
        "mcp_servers": ["serena"]
    },
    "/sc:git": {
        "name": "Git操作",
        "description": "バージョン管理操作",
        "icon": "🌳",
        "category": "version-control",
        "syntax": '/sc:git [--smart-commit] [--interactive]',
        "flags": ["--smart-commit", "--interactive"],
        "mcp_servers": []
    },
    "/sc:select-tool": {
        "name": "ツール選択",
        "description": "最適ツール選択",
        "icon": "🧰",
        "category": "utility",
        "syntax": '/sc:select-tool [--analyze] [--explain]',
        "flags": ["--analyze", "--explain"],
        "mcp_servers": []
    },
    "/sc:deploy": {
        "name": "デプロイ",
        "description": "アプリケーションデプロイ",
        "icon": "🚀",
        "category": "deployment",
        "syntax": '/sc:deploy',
        "flags": [],
        "mcp_servers": []
    },
    "/sc:refactor": {
        "name": "リファクタリング",
        "description": "コードリファクタリング",
        "icon": "♾️",
        "category": "maintenance",
        "syntax": '/sc:refactor',
        "flags": [],
        "mcp_servers": ["morphllm-fast-apply"]
    },
    "/sc:document": {
        "name": "ドキュメント化",
        "description": "ドキュメント生成",
        "icon": "📖",
        "category": "documentation",
        "syntax": '/sc:document',
        "flags": [],
        "mcp_servers": ["context7"]
    }
}

# 14 SuperClaude Agents (公式)
SUPERCLAUDE_AGENTS = {
    "@agent-system-architect": {
        "name": "システムアーキテクト",
        "description": "大規模分散システム設計",
        "icon": "🏢",
        "expertise": ["マイクロサービス", "スケーラビリティ", "統合パターン"],
        "auto_triggers": ["architecture", "microservices", "scalability", "distributed"]
    },
    "@agent-backend-architect": {
        "name": "バックエンドアーキテクト",
        "description": "堅牢なサーバーサイドシステム設計",
        "icon": "⚙️",
        "expertise": ["REST/GraphQL API", "データベース設計", "認証・認可"],
        "auto_triggers": ["API", "backend", "server", "database", "REST", "GraphQL"]
    },
    "@agent-frontend-architect": {
        "name": "フロントエンドアーキテクト",
        "description": "モダンWebアプリケーションアーキテクチャ",
        "icon": "🎨",
        "expertise": ["コンポーネント設計", "状態管理", "WCAG 2.1アクセシビリティ"],
        "auto_triggers": ["UI", "frontend", "React", "Vue", "Angular", "component", "accessibility"]
    },
    "@agent-devops-architect": {
        "name": "DevOpsアーキテクト",
        "description": "クラウドインフラとCI/CDパイプライン",
        "icon": "📦",
        "expertise": ["Kubernetes", "Terraform", "GitOps", "監視・ログ"],
        "auto_triggers": ["deploy", "CI/CD", "Docker", "Kubernetes", "infrastructure"]
    },
    "@agent-python-expert": {
        "name": "Pythonエキスパート",
        "description": "Python開発とデータサイエンス",
        "icon": "🐍",
        "expertise": ["Django/FastAPI", "データ分析", "機械学習"],
        "auto_triggers": [".py", "Python", "Django", "FastAPI", "pandas", "numpy"]
    },
    "@agent-security-engineer": {
        "name": "セキュリティエンジニア",
        "description": "アプリケーションセキュリティと脆弱性対策",
        "icon": "🔒",
        "expertise": ["OWASP Top 10", "脆弱性診断", "暗号化", "ゼロトラスト"],
        "auto_triggers": ["security", "auth", "OWASP", "vulnerability", "encryption"]
    },
    "@agent-performance-engineer": {
        "name": "パフォーマンスエンジニア",
        "description": "システムパフォーマンス最適化",
        "icon": "⚡",
        "expertise": ["プロファイリング", "ボトルネック分析", "キャッシュ最適化"],
        "auto_triggers": ["performance", "optimization", "speed", "latency", "cache"]
    },
    "@agent-quality-engineer": {
        "name": "品質エンジニア",
        "description": "包括的テスト戦略と品質保証",
        "icon": "🧪",
        "expertise": ["テスト設計", "TDD/BDD", "自動テスト", "E2Eテスト"],
        "auto_triggers": ["test", "quality", "QA", "coverage", "TDD", "BDD"]
    },
    "@agent-refactoring-expert": {
        "name": "リファクタリングエキスパート",
        "description": "コードリファクタリングとモダナイゼーション",
        "icon": "♾️",
        "expertise": ["デザインパターン", "SOLID原則", "レガシーコード改善"],
        "auto_triggers": ["refactor", "clean code", "technical debt", "legacy"]
    },
    "@agent-requirements-analyst": {
        "name": "要件アナリスト",
        "description": "要件分析とソリューション設計",
        "icon": "📋",
        "expertise": ["要件定義", "ユーザーストーリー", "受入基準"],
        "auto_triggers": ["requirement", "user story", "acceptance criteria", "specification"]
    },
    "@agent-root-cause-analyst": {
        "name": "根本原因分析アナリスト",
        "description": "体系的問題診断と根本原因分析",
        "icon": "🔍",
        "expertise": ["5つのなぜ", "魚骨図", "システム思考"],
        "auto_triggers": ["debug", "error", "issue", "problem", "troubleshoot"]
    },
    "@agent-technical-writer": {
        "name": "テクニカルライター",
        "description": "明確な技術ドキュメント作成",
        "icon": "📝",
        "expertise": ["APIドキュメント", "ユーザーガイド", "チュートリアル"],
        "auto_triggers": ["document", "README", "guide", "tutorial", "API docs"]
    },
    "@agent-learning-guide": {
        "name": "学習ガイド",
        "description": "教育的コンテンツと学習パス",
        "icon": "🎓",
        "expertise": ["段階的学習", "実践的例", "コンセプト説明"],
        "auto_triggers": ["learn", "explain", "teach", "understand", "concept"]
    },
    "@agent-socratic-mentor": {
        "name": "ソクラテスメンター",
        "description": "対話的問題解決と指導",
        "icon": "🤔",
        "expertise": ["引き出し質問", "批判的思考", "自己発見"],
        "auto_triggers": ["why", "how", "what if", "explore", "think"]
    }
}

# 6 Behavioral Modes (公式)
BEHAVIORAL_MODES = {
    "--brainstorm": {
        "name": "ブレインストーミングモード",
        "description": "協調的発見マインドセット",
        "icon": "🧠",
        "triggers": ["曖昧なリクエスト", "探索キーワード"],
        "characteristics": ["発散的思考", "創造的探索", "要件発見"]
    },
    "--introspect": {
        "name": "内省モード",
        "description": "推論プロセスの透明性",
        "icon": "🤔",
        "triggers": ["自己分析", "エラー回復"],
        "characteristics": ["推論露出", "思考過程共有", "自己修正"]
    },
    "--task-manage": {
        "name": "タスク管理モード",
        "description": "委譲による調整",
        "icon": "📋",
        "triggers": ["3ステップ以上", "複雑なスコープ"],
        "characteristics": ["タスク分解", "並列実行", "進捗追跡"]
    },
    "--orchestrate": {
        "name": "オーケストレーションモード",
        "description": "ツール選択と並列実行の最適化",
        "icon": "🎭",
        "triggers": ["マルチツール操作", "パフォーマンスニーズ"],
        "characteristics": ["最適ツール選択", "並列実行", "リソース管理"]
    },
    "--token-efficient": {
        "name": "トークン効率モード",
        "description": "シンボル強化コミュニケーション",
        "icon": "📊",
        "triggers": ["コンテキスト75%以上", "効率化ニーズ"],
        "characteristics": ["30-50%削減", "シンボル使用", "圧縮表現"]
    },
    "--loop": {
        "name": "ループモード",
        "description": "反復的改善サイクル",
        "icon": "🔄",
        "triggers": ["improve", "polish", "refine"],
        "characteristics": ["反復改善", "段階的最適化", "品質向上"]
    }
}

# Core Analysis Flags
ANALYSIS_FLAGS = {
    "--think": {
        "name": "標準分析",
        "description": "構造化分析（〜4Kトークン）",
        "triggers": ["5ファイル以上", "複雑な分析"]
    },
    "--think-hard": {
        "name": "深い分析",
        "description": "深い分析（〜10Kトークン）強化ツール付き",
        "triggers": ["アーキテクチャ分析", "システム依存関係"]
    },
    "--ultrathink": {
        "name": "最大深度分析",
        "description": "最大深度分析（〜32Kトークン）全ツール使用",
        "triggers": ["重要なシステム再設計", "レガシー現代化"]
    }
}

# MCP Server Flags
MCP_SERVER_FLAGS = {
    "--c7": {"server": "context7", "purpose": "公式ドキュメント、フレームワークパターン"},
    "--seq": {"server": "sequential-thinking", "purpose": "マルチステップ推論、デバッグ"},
    "--magic": {"server": "magic", "purpose": "UIコンポーネント生成"},
    "--play": {"server": "playwright", "purpose": "ブラウザテスト、E2E検証"},
    "--morph": {"server": "morphllm", "purpose": "一括変換、パターン編集"},
    "--serena": {"server": "serena", "purpose": "プロジェクトメモリ、シンボル操作"}
}

# Execution Control Flags
EXECUTION_FLAGS = {
    "--safe-mode": {
        "description": "最大検証、保守的実行",
        "triggers": ["本番環境", "リソース使用率85%以上"]
    },
    "--validate": {
        "description": "実行前リスク評価",
        "triggers": ["リスク0.7以上", "本番環境"]
    },
    "--delegate": {
        "description": "サブエージェント並列処理",
        "triggers": ["7ディレクトリ以上", "50ファイル以上"]
    },
    "--loop": {
        "description": "反復的改善サイクル",
        "triggers": ["improve", "polish", "refine"]
    }
}

# Command Categories
COMMAND_CATEGORIES = {
    "discovery": ["brainstorm"],
    "development": ["implement", "build"],
    "analysis": ["analyze"],
    "strategy": ["business-panel"],
    "debugging": ["troubleshoot"],
    "quality": ["test"],
    "enhancement": ["improve"],
    "architecture": ["design"],
    "documentation": ["explain", "index", "document"],
    "management": ["task"],
    "automation": ["workflow"],
    "maintenance": ["cleanup", "refactor"],
    "planning": ["estimate"],
    "review": ["reflect"],
    "coordination": ["spawn"],
    "version-control": ["git"],
    "utility": ["select-tool"],
    "deployment": ["deploy"]
}