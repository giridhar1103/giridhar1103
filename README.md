<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/hero-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/hero-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="100%" alt="An orange robot sends tool calls down a cable to six small robots, one for each of Giridhar's projects, and each sends back a result. Answer: builds AI agents that use tools, show their sources and check their answers.">
</picture>

I'm Giridhar Achuthananda, an AI engineer in Tempe, Arizona. I build agents that use tools, cite their sources and have their answers checked before anyone sees them. I came to this from data engineering, so I often build the pipelines underneath too.

## About me `resources/read`

| Now | AI Engineer at Indypendent Bytes |
|:--|:--|
| **Studied** | MS in Data Science, Analytics and Engineering, Arizona State University, 2026 |
| **Before this** | `awaiting human input` <!-- TODO: last role or degree before the master's --> |
| **Building** | `awaiting human input` <!-- TODO: what you're working on this month --> |
| **Learning** | `awaiting human input` <!-- TODO: one thing you're getting better at --> |
| **Open to** | `awaiting human input` <!-- TODO: roles, locations and start date --> |
| **Ask me about** | `awaiting human input` <!-- TODO: two topics you could talk about for an hour --> |
| **Off the clock** | `awaiting human input` <!-- TODO: a hobby, a team, a place to eat --> |

## Projects `tools/list`

Six projects, each run by its own small agent. The tool names are my shorthand, but OddClause, NYCynapse.Ai and BreakStorm really do ship MCP servers. Open a result to see how each number was measured.

<p><a href="https://github.com/giridhar1103/RevPr_AgenticPrReview">
<picture>
  <source media="(max-width: 600px)" srcset="assets/revpr-phone.svg">
  <img src="assets/revpr.svg" width="100%" alt="RevPr. A robot with a magnifying glass for an eye finds a bug walking across a code diff. Tool call: review_pull_request. Result: 21 of 24 real bugs caught in testing.">
</picture>
</a></p>

**[RevPr](https://github.com/giridhar1103/RevPr_AgenticPrReview)** reviews a pull request against the whole repository, then a second model call tries to reject each finding. [Try it live](https://giriworks.com/revpr)

<details>
<summary>Result of <code>review_pull_request</code></summary>

```json
{
  "isError": false,
  "structuredContent": {
    "caught": "21 of 24 bugs",
    "test": "real fixes from 12 Python projects, reversed",
    "findings_away_from_the_bug": "1 across 24 reviews",
    "median_time": "50 seconds",
    "limit": "the bugs are public, so the model may have seen them"
  }
}
```

</details>

<p><a href="https://github.com/giridhar1103/OddClause">
<picture>
  <source media="(max-width: 600px)" srcset="assets/oddclause-phone.svg">
  <img src="assets/oddclause.svg" width="100%" alt="OddClause. A robot with two heads compares two contracts, one saying 30 days and the other 45 days. Tool call: find_contradictions. Result: 45 of 47 planted conflicts found in contracts.">
</picture>
</a></p>

**[OddClause](https://github.com/giridhar1103/OddClause)** finds where a set of contracts disagrees and shows both clauses on the original pages. [Try it live](https://giriworks.com/oddclause/)

<details>
<summary>Result of <code>find_contradictions</code></summary>

```json
{
  "isError": false,
  "structuredContent": {
    "found": "45 of 47 conflicts",
    "test": "16 held-out real contracts, conflicts planted",
    "false_alarms": "0 of 48 traps",
    "harder_test": "14 of 20 conflicts, 3 of 25 traps flagged",
    "tokens_per_18_pages": "about 24,000, down from 180,000"
  }
}
```

</details>

<p><a href="https://github.com/giridhar1103/NYCynapse.Ai">
<picture>
  <source media="(max-width: 600px)" srcset="assets/nycynapse-phone.svg">
  <img src="assets/nycynapse.svg" width="100%" alt="NYCynapse.Ai. A taxi-shaped robot stands by the New York skyline as a map pin lands on a tower and a train passes below. Tool call: ask_new_york. Result: 1 billion rows of city data behind the answers.">
</picture>
</a></p>

**[NYCynapse.Ai](https://github.com/giridhar1103/NYCynapse.Ai)** answers questions about New York from a lakehouse, live city feeds and the web, with sources and a map. [Try it live](https://giriworks.com/nycynapse/)

<details>
<summary>Result of <code>ask_new_york</code></summary>

```json
{
  "isError": false,
  "structuredContent": {
    "looks_in": ["the lakehouse", "live city feeds", "the web"],
    "budget_per_answer": "9 tool calls, 150 seconds",
    "status": "beta",
    "limit": "a strict judge finds a serious error in about 1 turn in 10"
  }
}
```

</details>

<p><a href="https://github.com/giridhar1103/multi-agent-data-reliability-lab">
<picture>
  <source media="(max-width: 600px)" srcset="assets/reliability-phone.svg">
  <img src="assets/reliability.svg" width="100%" alt="Data Reliability Lab. A robot in a hard hat fixes a leaking data pipe and the gauge returns to green. Tool call: investigate_metric. Result: 4 checks on separate snapshots before a fix counts.">
</picture>
</a></p>

**[Data Reliability Lab](https://github.com/giridhar1103/multi-agent-data-reliability-lab)** traces a wrong SQL number to its cause, proposes a fix and tests it. Its reviewer can also choose to change nothing when the data can't support a fix.

<details>
<summary>Result of <code>investigate_metric</code></summary>

```json
{
  "isError": false,
  "structuredContent": {
    "a_fix_must_match": "the incident and 3 regression snapshots",
    "data": "synthetic commerce, 6 incident types",
    "live_run_single_agent": "6 of 6",
    "live_run_multi_agent": "2 of 6, with 4 model call failures",
    "limit": "too small a run to say which setup is better"
  }
}
```

</details>

<p><a href="https://github.com/giridhar1103/EarlyBlip">
<picture>
  <source media="(max-width: 600px)" srcset="assets/earlyblip-phone.svg">
  <img src="assets/earlyblip.svg" width="100%" alt="EarlyBlip. A robot with a radar dish on its head watches one blip grow into a rising bar chart. Tool call: find_rising_tech. Result: 76% of its top 10 tech picks kept growing.">
</picture>
</a></p>

**[EarlyBlip](https://github.com/giridhar1103/EarlyBlip)** spots tools and ideas taking off on Hacker News and explains why, with checked quotes. [Try it live](https://giriworks.com/earlyblip/)

<details>
<summary>Result of <code>find_rising_tech</code></summary>

```json
{
  "isError": false,
  "structuredContent": {
    "kept_growing": "76% of top 10 technologies",
    "test": "14 past weeks, using only data from the time",
    "ranking_by_mentions": "7%",
    "ranking_by_growth": "ties on technologies, 19 points worse on phrases"
  }
}
```

</details>

<p><a href="https://github.com/giridhar1103/BreakStorm">
<picture>
  <source media="(max-width: 600px)" srcset="assets/breakstorm-phone.svg">
  <img src="assets/breakstorm.svg" width="100%" alt="BreakStorm. A television-shaped robot watches ad slots fill up after a human hand presses an approve button. Tool call: propose_config_change. Result: 20% to 86% paid ad fill in a simulated spike.">
</picture>
</a></p>

**[BreakStorm](https://github.com/giridhar1103/BreakStorm)** is a C++20 ad server for live streams. An agent can propose changes over MCP, but only a person can apply them. [Try it live](https://giriworks.com/breakstorm/)

<details>
<summary>Result of <code>propose_config_change</code></summary>

```json
{
  "isError": false,
  "structuredContent": {
    "paid_fill": "20% to 86%, by buying ads early",
    "traffic": "simulated",
    "agent_can": ["read", "propose"],
    "agent_cannot": ["approve", "apply"],
    "approvals_expire_after": "15 minutes"
  }
}
```

</details>

**The data side:** [NYCynapse Lake](https://github.com/giridhar1103/NYCynapse_Lake) (batch and live city data on DuckLake), [GitHub Analytics Pipeline](https://github.com/giridhar1103/GithubAnalyticsPipeline) (S3, Glue and Athena, built with Terraform) and [FareLab](https://github.com/giridhar1103/AirFare_PricingAnalytics) (airfare forecasting on US DOT records).

## Stack

<picture>
  <source media="(max-width: 600px)" srcset="assets/stack-phone.svg">
  <img src="assets/stack.svg" width="100%" alt="The small robots run a conveyor belt of crates labelled with the tools listed below.">
</picture>

- **Agents:** Python, LangGraph, LangChain, MCP, RAG, structured outputs, LLM evaluation
- **Data:** SQL, PostgreSQL, pgvector, DuckDB, PySpark, AWS
- **Running it:** FastAPI, Docker, OpenTelemetry, GitHub Actions, Terraform

## Say hello `elicitation/create`

<picture>
  <source media="(max-width: 600px)" srcset="assets/crew-phone.svg">
  <img src="assets/crew.svg" width="100%" alt="The whole crew lines up and waves. A speech bubble asks: want to talk to the real one?">
</picture>

<a href="https://www.linkedin.com/in/giri11"><img src="assets/button-accept.svg" height="48" alt="Accept: message me on LinkedIn"></a> <a href="https://giriworks.com"><img src="assets/button-decline.svg" height="48" alt="Decline: just look around giriworks.com"></a>

<!-- TODO: an address you're happy to make public, as "Or email: ..." -->

<details>
<summary>Bring your own agent</summary>

This page works as an MCP server too. [GitMCP](https://gitmcp.io), a free service I don't run, serves any public repository to your assistant:

```json
{
  "mcpServers": {
    "giridhar": { "url": "https://gitmcp.io/giridhar1103/giridhar1103" }
  }
}
```

Then ask it: "Which of Giridhar's projects has a person approve what the agent does?"

</details>
