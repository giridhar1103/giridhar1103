<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/hero-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/hero-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="100%" alt="A robot runs an agent trace. Asked who Giridhar is, it reads three repos, drops the old README as out of date, and answers: builds AI agents that use tools, show their sources and check their answers.">
</picture>

I'm Giridhar Achuthananda, an AI engineer in Tempe, Arizona. I build agents that use tools, cite their sources and have their answers checked before anyone sees them. I came to this from data engineering, so I often build the pipelines underneath too.

Now: AI Engineer at Indypendent Bytes. MS in Data Science, Analytics and Engineering, Arizona State University, 2026.

## `tools/list`

My projects, written as tools an agent could call.

**[RevPr](https://github.com/giridhar1103/RevPr_AgenticPrReview)** `review_pull_request(url)` · [live](https://giriworks.com/revpr)

> Reviews a pull request against the whole repository, then a second model call tries to reject each finding. In testing it caught 21 of 24 real bugs put back into Python projects.

**[OddClause](https://github.com/giridhar1103/OddClause)** `find_contradictions(pdfs)` · [live](https://giriworks.com/oddclause/)

> Finds where a set of contracts disagrees and shows both clauses on the original pages. It found 45 of 47 conflicts planted in held-out contracts and flagged none of 48 traps.

**[NYCynapse.Ai](https://github.com/giridhar1103/NYCynapse.Ai)** `ask_new_york(question)` · [live](https://giriworks.com/nycynapse/)

> Answers questions about New York from a lakehouse, live city feeds and the web, with sources and a map. Still a beta: a strict model judge finds a serious error in about 1 answer in 10.

**[Data Reliability Lab](https://github.com/giridhar1103/multi-agent-data-reliability-lab)** `investigate_metric(incident)`

> Agents trace a wrong SQL number to its cause, propose a fix and test it. A reviewer agent can also choose to change nothing when the data can't support a fix.

**[EarlyBlip](https://github.com/giridhar1103/EarlyBlip)** `find_rising_tech(week)` · [live](https://giriworks.com/earlyblip/)

> Spots tools and ideas taking off on Hacker News and explains why, with checked quotes. In a 14-week backtest, 76% of its top 10 technologies kept growing, level with ranking by growth alone.

**[BreakStorm](https://github.com/giridhar1103/BreakStorm)** `propose_config_change(change)` · [live](https://giriworks.com/breakstorm/)

> A C++20 ad server for live streams. An agent can propose changes over MCP, but only a person can apply them. Buying ads early raised paid fill from 20% to 86% in a simulated traffic spike.

**The data side:** [NYCynapse Lake](https://github.com/giridhar1103/NYCynapse_Lake) (batch and live city data on DuckLake), [GitHub Analytics Pipeline](https://github.com/giridhar1103/GithubAnalyticsPipeline) (S3, Glue and Athena, built with Terraform) and [FareLab](https://github.com/giridhar1103/AirFare_PricingAnalytics) (airfare forecasting on US DOT records).

## `stack`

- **Agents:** Python, LangGraph, LangChain, MCP, RAG, structured outputs, LLM evaluation
- **Data:** SQL, PostgreSQL, pgvector, DuckDB, PySpark, AWS
- **Running it:** FastAPI, Docker, OpenTelemetry, GitHub Actions, Terraform

## `handoff_to_human`

[LinkedIn](https://www.linkedin.com/in/giri11) · [giriworks.com](https://giriworks.com)
