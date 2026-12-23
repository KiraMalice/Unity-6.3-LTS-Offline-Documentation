---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Recorder.CollectFromAllThreads.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Recorder.CollectFromAllThreads.html"
source_sha256: 3b0f0f6068acb872f5933a633fc44a2cc2709debcadce843d1097ea8a98a0bb2
---

# [Recorder](Profiling.Recorder.md).CollectFromAllThreads

## Declaration

```csharp
public void CollectFromAllThreads();
```

### Description

Configures the recorder to collect samples from all threads.

A recorder collects sample data from all threads by default, but if you have configured it to collect from only a single thread using [Recorder.FilterToCurrentThread](Profiling.Recorder.FilterToCurrentThread.md), then you can call this method afterwards to resume collection from all threads.
