#!/usr/bin/env python3
"""CLI for Ask Moeez — AI-Powered Financial Assistant."""

from src.agent import run_query


def main() -> None:
    print("=" * 60)
    print("  Ask Moeez — AI-Powered Financial Assistant")
    print("  J.P. Morgan–inspired · LangChain + OpenAI")
    print("=" * 60)
    print("Type a question (or 'quit' to exit).\n")
    print("Examples:")
    print("  • Run a DCF: base FCF 150M, growth 10/7/5%, WACC 9.5%, terminal 2.5%")
    print("  • What churn drivers show up in the telecom sample data?")
    print("  • If we have 50k customers at 24% churn and $85 MRR, what's ARR at risk?\n")

    while True:
        try:
            question = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            break
        if not question:
            continue
        if question.lower() in {"quit", "exit", "q"}:
            print("Goodbye.")
            break
        print("\nAsk Moeez:\n")
        print(run_query(question))
        print()


if __name__ == "__main__":
    main()
