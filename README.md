# Tink / Atlas

A desktop agent can keep working long after the person who started a task has moved on. I wanted a way to define which work belongs to that agent, how long the assignment lasts and which memories it can use.

Tink / Atlas is my independent prototype built around [Hermes Agent](https://github.com/NousResearch/hermes-agent). I built the worker management layer, model routing and scoped retrieval. The control service uses FastAPI and SQLite. Retrieval combines full-text search and linked records. The desktop client uses React and Electron. This prototype is separate from my deployed dealership agents.

## How it works

```mermaid
flowchart LR
  A[Desktop client] --> B[Control service]
  B --> C[Time-limited assignment]
  C --> D[Local worker]
  D --> E[Scoped recall]
  D --> F[Model routing]
```

## What can a worker recall?

**An assignment needs an end.** A worker that remembers a previous task should still check its current scope before retrieving any context. A lease makes the boundary explicit.

The example gives a simulated worker a design task in a fictional studio. It can retrieve a color note for that task. A different workspace returns nothing, and the original assignment expires at tick 12. The local model illustrates the decision rule with a simulated clock. A distributed service also needs authenticated workers and server-side enforcement.

[![A change of workspace or an expired lease stops the lookup. Output from the synthetic example.](demo.png)](walkthrough.gif)

[Watch the walkthrough](walkthrough.gif) · [Read the example](demo.py) · [Inspect the tests](test_demo.py)

## Run locally

Python 3.10 or newer, standard library only. From the repository root, run

```sh
python3 demo.py
python3 -m unittest -v
```

Set the clock to 11, then 12. The first request should succeed and the second should expire at the boundary.

---

[Omar Alsadoon](https://github.com/Seomzo) · This case study includes an independently written teaching example with synthetic inputs. The original implementation and operational data are private.
