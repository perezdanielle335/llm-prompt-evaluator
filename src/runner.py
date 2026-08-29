# -*- coding: utf-8 -*-
from src.evaluator import PromptEvaluator, TestCase

def main():
    evaluator = PromptEvaluator()
    suite = [
        TestCase(
            prompt_input="Summarize customer feedback into JSON with 'sentiment' and 'summary'.",
            expected_keywords=["service", "satisfied"],
            required_json_keys=["sentiment", "summary"],
            max_tokens=50
        )
    ]
    sample_response = '{"sentiment": "positive", "summary": "Customer was very satisfied with our fast service."}'
    results = evaluator.run_suite(suite, [sample_response])
    print("=== LLM Benchmark Evaluation Results ===")
    for r in results:
        print(f"Prompt: {r['input']}")
        print(f"Scores: {r['scores']}")

if __name__ == "__main__":
    main()
