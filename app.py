from scorer import PromptQualityScorer

def main():
    scorer = PromptQualityScorer()

    user_prompt = input("\nEnter a prompt to evaluate:\n> ")

    result = scorer.score_prompt(user_prompt)

    print("\n=== PROMPT QUALITY REPORT ===\n")

    for criterion in ["clarity", "specificity", "context", "output_constraints", "persona"]:
        item = result[criterion]
        print(f"{criterion.capitalize()}: {item['score']}/10")
        print(f"Reason: {item['reason']}\n")

    print(f"FINAL SCORE: {result['final_score']}/10\n")
    print("Summary:")
    print(result["summary"])

    print("\nSuggestions to Improve:")
    for s in result["suggestions"]:
        print(f"- {s}")


if __name__ == "__main__":
    main()
