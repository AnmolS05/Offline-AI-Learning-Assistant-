# Part 1 Solutions — The Big Picture

1. Ordinary ChatGPT runs on remote cloud servers over the internet. Without an internet connection, the tablet cannot reach those servers.
2. Student tablet (`static/index.html`) → Classroom HTTP server (`src/server.py`) → SQLite cache check (`src/database.py`) → on a cache miss, TF-IDF retriever (`src/retrieval.py`) + inference engine (`src/inference_engine.py` / `llama2.c`).
3. **False.** They are **analytical estimates** computed from `battery_wh / watts * 60` (`42 / 18 * 60 = 140.0 min`, `42 / 10.5 * 60 = 240.0 min`).
4. If flagging only marked the log table, the bad answer would remain active in `answer_cache` and future students asking the same question would immediately receive the wrong answer again.
5. Streaming lowers **perceived wait time** (measured as Time to First Token, TTFT) so students see progress immediately instead of staring at a blank screen.
6. **Connectivity**: Offline Tutor works on local Wi-Fi with zero internet vs cloud requires stable WAN. **Hardware cost**: Runs on a single CPU laptop vs cloud requires remote GPU clusters (plus ongoing API fees). **Hallucination risk**: TF-IDF retrieval grounds answers with exact Grade/Chapter/Page citations (`93.27%` recall vs `8.33%` tiny model alone).
