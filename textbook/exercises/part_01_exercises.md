# Part 1 Exercises — The Big Picture

## Beginner (Understand & Reproduce)
1. **In your own words**: Why can a rural classroom laptop without internet *not* use ordinary ChatGPT?
2. **Trace the flow**: A student clicks **Ask Tutor** on `static/index.html`. List the 4 main components their question visits before an answer streams back.
3. **True or False**: Our battery runtime numbers (`140.0 min` vs `240.0 min`) were measured by draining a physical laptop battery with a stopwatch.

## Intermediate (Modify & Debug)
4. Suppose the teacher sees a wrong answer on `static/teacher.html` and clicks **Flag**. Why is it important that flagging *also* updates the SQLite cache and not just the log table?
5. Why does the student UI use **streaming** (showing words piece by piece) instead of waiting until the whole answer is finished?

## Advanced (Design & Interview)
6. Compare our Offline AI Tutor with a cloud API chatbot on three axes: **connectivity**, **hardware cost**, and **hallucination risk**.
