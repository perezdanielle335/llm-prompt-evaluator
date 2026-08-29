# -*- coding: utf-8 -*-
import json
import re

class MetricEvaluator:
    @staticmethod
    def json_compliance(output_str: str, required_keys: list) -> float:
        try:
            # Extract JSON block
            match = re.search(r'\{.*\}', output_str, re.DOTALL)
            if not match:
                return 0.0
            data = json.loads(match.group(0))
            if not isinstance(data, dict):
                return 0.0
            matched_keys = sum(1 for k in required_keys if k in data)
            return matched_keys / len(required_keys) if required_keys else 1.0
        except Exception:
            return 0.0

    @staticmethod
    def keyword_containment(output_str: str, keywords: list) -> float:
        if not keywords:
            return 1.0
        text = output_str.lower()
        matched = sum(1 for kw in keywords if kw.lower() in text)
        return matched / len(keywords)

    @staticmethod
    def token_length_penalty(output_str: str, max_tokens: int) -> float:
        word_count = len(output_str.split())
        if word_count <= max_tokens:
            return 1.0
        return max(0.0, 1.0 - (word_count - max_tokens) / max_tokens)
