---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/programming-distribute-work-threads.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/programming-distribute-work-threads.html"
source_sha256: fc2014431c9b76035e670b300ea09ca3d07c158e0f955c35a44388173513ae3f
---

# Distribute work across threads

Unity provides different options for work that you don’t want to run inline on the main thread. The job system schedules small units of work across worker threads to use all available CPU cores. The `Awaitable` class integrates C# `async` and `await` with Unity’s frame loop, letting a method suspend and resume without blocking the main thread.

| **Topic** | **Description** |
| --- | --- |
| **[Write multithreaded code with the job system](job-system.md)** | Use Unity’s job system to get the most out of multi-core CPUs and parallelize your algorithms. |
| **[Asynchronous programming with the Awaitable class](async-await-support.md)** | Asynchronous programming in Unity with the .NET `async` and `await` keywords and Unity’s own custom `Awaitable` class. |

## Additional resources

- [Split tasks across frames with coroutines](coroutines-section.md)
- [Burst compilation](burst/script-compilation-burst)
- [Unity Profiler](Profiler.md)
