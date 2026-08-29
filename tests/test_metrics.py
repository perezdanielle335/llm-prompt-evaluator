# -*- coding: utf-8 -*-
from src.metrics import MetricEvaluator
from src.evaluator import PromptEvaluator, TestCase

def test_json_compliance():
    resp = '{"name": "Alice", "role": "admin"}'
    score = MetricEvaluator.json_compliance(resp, ["name", "role", "email"])
    assert round(score, 2) == 0.67

def test_evaluator_pipeline():
    evaluator = PromptEvaluator()
    tc = TestCase("Test input", ["apple"], ["fruit"])
    resp = '{"fruit": "apple is a sweet fruit"}'
    res = evaluator.evaluate_response(tc, resp)
    assert res["overall_score"] > 0.8
