# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import List, Dict
from src.metrics import MetricEvaluator

@dataclass
class TestCase:
    prompt_input: str
    expected_keywords: List[str]
    required_json_keys: List[str]
    max_tokens: int = 150

class PromptEvaluator:
    def __init__(self, metrics: MetricEvaluator = None):
        self.metrics = metrics or MetricEvaluator()

    def evaluate_response(self, test_case: TestCase, response_text: str) -> Dict[str, float]:
        kw_score = self.metrics.keyword_containment(response_text, test_case.expected_keywords)
        json_score = self.metrics.json_compliance(response_text, test_case.required_json_keys)
        len_score = self.metrics.token_length_penalty(response_text, test_case.max_tokens)

        # Weighted overall quality
        overall = (kw_score * 0.4) + (json_score * 0.4) + (len_score * 0.2)
        return {
            "keyword_score": round(kw_score, 3),
            "json_score": round(json_score, 3),
            "length_penalty_score": round(len_score, 3),
            "overall_score": round(overall, 3)
        }

    def run_suite(self, test_cases: List[TestCase], mock_responses: List[str]) -> List[dict]:
        results = []
        for tc, resp in zip(test_cases, mock_responses):
            eval_res = self.evaluate_response(tc, resp)
            results.append({"input": tc.prompt_input, "scores": eval_res})
        return results
