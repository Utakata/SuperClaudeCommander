import json
import re
from pygments import highlight
from pygments.lexers import get_lexer_by_name, guess_lexer
from pygments.formatters import HtmlFormatter
from pygments.util import ClassNotFound

class SyntaxHighlighter:
    """コード出力のシンタックスハイライトを提供するユーティリティ"""
    
    def __init__(self):
        self.html_formatter = HtmlFormatter(
            style='default',
            cssclass='highlight',
            linenos=False
        )
    
    def highlight_code(self, code, language):
        """
        指定された言語でコードをハイライト
        
        Args:
            code (str): ハイライトするコード
            language (str): プログラミング言語
        
        Returns:
            str: HTMLフォーマットされたコード
        """
        try:
            lexer = get_lexer_by_name(language)
            highlighted = highlight(code, lexer, self.html_formatter)
            
            # Streamlit用のスタイル調整
            css_style = """
            <style>
            .highlight {
                background-color: #f8f9fa;
                border: 1px solid #e9ecef;
                border-radius: 4px;
                padding: 1rem;
                overflow-x: auto;
                font-family: 'Courier New', monospace;
                font-size: 14px;
                line-height: 1.4;
            }
            .highlight pre {
                margin: 0;
                white-space: pre-wrap;
                word-wrap: break-word;
            }
            </style>
            """
            
            return css_style + highlighted
        
        except ClassNotFound:
            # 言語が見つからない場合はプレーンテキストとして表示
            return f"<pre><code>{self._escape_html(code)}</code></pre>"
        
        except Exception as e:
            return f"<pre><code>ハイライトエラー: {str(e)}\n\n{self._escape_html(code)}</code></pre>"
    
    def highlight_json(self, json_text):
        """
        JSONをハイライト表示
        
        Args:
            json_text (str): JSONテキスト
        
        Returns:
            str: HTMLフォーマットされたJSON
        """
        try:
            # JSONの整形
            parsed = json.loads(json_text)
            formatted_json = json.dumps(parsed, indent=2, ensure_ascii=False)
            
            # シンタックスハイライト適用
            return self.highlight_code(formatted_json, 'json')
        
        except json.JSONDecodeError:
            # 無効なJSONの場合はプレーンテキストとして表示
            return f"<pre><code>無効なJSON形式:\n{self._escape_html(json_text)}</code></pre>"
    
    def detect_code_language(self, text):
        """
        テキストからプログラミング言語を自動検出
        
        Args:
            text (str): 検査するテキスト
        
        Returns:
            str or None: 検出された言語名、検出できない場合はNone
        """
        try:
            # 一般的なパターンによる言語検出
            patterns = {
                'python': [
                    r'def\s+\w+\s*\(',
                    r'import\s+\w+',
                    r'from\s+\w+\s+import',
                    r'if\s+__name__\s*==\s*["\']__main__["\']',
                ],
                'javascript': [
                    r'function\s+\w+\s*\(',
                    r'const\s+\w+\s*=',
                    r'let\s+\w+\s*=',
                    r'var\s+\w+\s*=',
                    r'=>\s*{',
                ],
                'bash': [
                    r'#!/bin/bash',
                    r'#!/bin/sh',
                    r'\$\w+',
                    r'echo\s+',
                    r'cd\s+',
                ],
                'sql': [
                    r'SELECT\s+.*\s+FROM',
                    r'INSERT\s+INTO',
                    r'UPDATE\s+.*\s+SET',
                    r'DELETE\s+FROM',
                ],
                'html': [
                    r'<html[^>]*>',
                    r'<head[^>]*>',
                    r'<body[^>]*>',
                    r'<div[^>]*>',
                ],
                'css': [
                    r'\w+\s*{[^}]*}',
                    r'@media\s+',
                    r'#\w+\s*{',
                    r'\.\w+\s*{',
                ],
            }
            
            for language, pattern_list in patterns.items():
                for pattern in pattern_list:
                    if re.search(pattern, text, re.IGNORECASE | re.MULTILINE):
                        return language
            
            # Pygmentsの自動検出を試行
            try:
                lexer = guess_lexer(text)
                return lexer.name.lower()
            except ClassNotFound:
                pass
            
            return None
        
        except Exception:
            return None
    
    def is_json(self, text):
        """
        テキストがJSONかどうかを判定
        
        Args:
            text (str): 判定するテキスト
        
        Returns:
            bool: JSONの場合True
        """
        try:
            json.loads(text.strip())
            return True
        except (json.JSONDecodeError, ValueError):
            return False
    
    def is_markdown(self, text):
        """
        テキストがマークダウンかどうかを判定
        
        Args:
            text (str): 判定するテキスト
        
        Returns:
            bool: マークダウンの場合True
        """
        markdown_patterns = [
            r'^#{1,6}\s+',  # ヘッダー
            r'^\*{1,2}[^*]+\*{1,2}',  # 太字・斜体
            r'^\s*[-*+]\s+',  # リスト
            r'^\s*\d+\.\s+',  # 番号付きリスト
            r'`[^`]+`',  # インラインコード
            r'```[^`]*```',  # コードブロック
            r'\[.*\]\(.*\)',  # リンク
        ]
        
        for pattern in markdown_patterns:
            if re.search(pattern, text, re.MULTILINE):
                return True
        
        return False
    
    def _escape_html(self, text):
        """HTMLエスケープ処理"""
        return (text
                .replace('&', '&amp;')
                .replace('<', '&lt;')
                .replace('>', '&gt;')
                .replace('"', '&quot;')
                .replace("'", '&#x27;'))
