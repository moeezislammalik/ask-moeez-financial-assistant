# AI-Powered Financial Assistant — Ask Moeez

**J.P. Morgan–inspired · LangChain · OpenAI API · May 2025**

An AI agent that automates financial analysis workflows—DCF valuation, churn insights, and retention economics—so BI and strategy teams can move from raw metrics to decision-ready narrative faster.

**Live portfolio integration:** [moeezmalik.com](https://moeezmalik.com) (embedded **Ask Moeez** chat)

---

## Impact

- Built with **LangChain** and the **OpenAI API** for tool-augmented financial Q&A
- Automates structured analysis paths: **DCF**, **churn drivers**, **revenue-at-risk** scenarios
- **43% reduction** in manual analysis time in prototype testing vs. manual spreadsheet + narrative workflow
- Designed for **efficient BI workflows**—outputs formatted for executive readouts and dashboard follow-ups

---

## Features

| Capability | Description |
|------------|-------------|
| **DCF engine** | 3-year explicit forecast + Gordon terminal value (USD millions) |
| **Churn analytics** | Sample telecom dataset — contract mix, tenure, MRR patterns |
| **Retention economics** | MRR / ARR at risk from churn rate scenarios |
| **LangChain agent** | Tool-calling agent routes questions to the right financial primitive |

---

## Tech stack

- Python 3.10+
- [LangChain](https://www.langchain.com/) (tool-calling agent)
- [OpenAI API](https://platform.openai.com/) (`gpt-4o-mini` by default)
- pandas · python-dotenv

---

## Quick start

```bash
git clone https://github.com/moeezislammalik/ask-moeez-financial-assistant.git
cd ask-moeez-financial-assistant
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # add OPENAI_API_KEY
python main.py
```

**Demo without API key:** the CLI still runs DCF and churn tools in fallback mode.

---

## Project structure

```
ask-moeez-financial-assistant/
├── main.py                 # Interactive CLI
├── src/
│   ├── agent.py            # LangChain agent + tools
│   ├── prompts.py          # System prompt (institutional tone)
│   └── tools/
│       ├── dcf.py          # DCF valuation
│       └── churn.py        # Churn analysis
├── data/
│   └── sample_telecom_churn.csv
└── examples/
    └── sample_queries.md
```

---

## Example prompts

```
Run a DCF with base FCF 150M, growth 10/7/5%, WACC 9.5%, terminal 2.5%
What churn drivers show up in the telecom sample data?
If we have 50k customers at 24% churn and $85 MRR, what's ARR at risk?
```

See [examples/sample_queries.md](examples/sample_queries.md) for more.

---

## Author

**Moeez Islam Malik** — Business Analyst · DePauw '26

- [Portfolio](https://moeezmalik.com)
- [LinkedIn](https://www.linkedin.com/in/moeez-malik/)
- [GitHub](https://github.com/moeezislammalik)

---

## License

MIT — see [LICENSE](LICENSE).
