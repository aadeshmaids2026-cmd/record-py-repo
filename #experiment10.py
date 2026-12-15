# Experiment 10: Prompt Design and Evaluation Using Generative AI
# Rule-based comparison of weak and improved prompts from a CSV file.

from pathlib import Path

import pandas as pd


DATA_FILE = Path(__file__).with_name("experiment_10_prompt_evaluation.csv")
REQUIRED_COLUMNS = {"Prompt_ID", "Task", "Weak_Prompt", "Improved_Prompt"}


def evaluate_prompt(prompt):
    """Score a prompt against five basic prompt design criteria."""
    text = str(prompt).lower()
    features = {
        "Role": any(word in text for word in ("act as", "you are")),
        "Context": any(word in text for word in (
            "student", "manager", "college", "project", "report"
        )),
        "Clear task": any(word in text for word in (
            "explain", "draft", "review", "summarize", "compare"
        )),
        "Constraints": any(word in text for word in (
            "words", "bullet", "under", "three", "five"
        )),
        "Output format": any(word in text for word in (
            "table", "subject", "bullet points", "example"
        )),
    }
    return sum(features.values()), features


def main():
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Input file not found: {DATA_FILE.name}. Keep it beside this script."
        )

    df = pd.read_csv(DATA_FILE)
    missing_columns = REQUIRED_COLUMNS - set(df.columns)
    if missing_columns:
        raise ValueError(
            "CSV is missing required columns: " + ", ".join(sorted(missing_columns))
        )
    if df.empty:
        raise ValueError("The prompt evaluation CSV contains no records.")

    print("----- PROMPT DESIGN AND EVALUATION -----")
    for _, row in df.iterrows():
        weak_score, _ = evaluate_prompt(row["Weak_Prompt"])
        improved_score, features = evaluate_prompt(row["Improved_Prompt"])

        print(f"\nPrompt ID: {row['Prompt_ID']} | Task: {row['Task']}")
        print(f"Weak prompt score     : {weak_score}/5")
        print(f"Improved prompt score : {improved_score}/5")
        print("Satisfied features    :",
              ", ".join(key for key, value in features.items() if value) or "None")
        print("Evaluation            :",
              "Improved" if improved_score > weak_score else "Needs review")

    df["Weak_Score"] = df["Weak_Prompt"].apply(lambda value: evaluate_prompt(value)[0])
    df["Improved_Score"] = df["Improved_Prompt"].apply(
        lambda value: evaluate_prompt(value)[0]
    )

    print("\n----- OVERALL SUMMARY -----")
    print("Average weak prompt score    :", round(df["Weak_Score"].mean(), 2))
    print("Average improved prompt score:", round(df["Improved_Score"].mean(), 2))
    print("\nEvaluation completed. This is a rule-based prompt-quality checklist, "
          "not an LLM evaluation.")


if __name__ == "__main__":
    main()
