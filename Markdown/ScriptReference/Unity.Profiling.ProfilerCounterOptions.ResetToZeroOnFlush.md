---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerCounterOptions.ResetToZeroOnFlush.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerCounterOptions.ResetToZeroOnFlush.html"
source_sha256: 3d2027ccf35ebc2e2cea74b2ca27657abd9bae577b32b17c775c95b9fb7a4323
---

# [ProfilerCounterOptions](Unity.Profiling.ProfilerCounterOptions.md).ResetToZeroOnFlush

## Declaration

```csharp

```

### Description

Specifies that the counter's current value should be reset to zero each time it is reported to the Unity Profiler.

If the counter has also been configured with [ProfilerCounterOptions.FlushOnEndOfFrame](Unity.Profiling.ProfilerCounterOptions.FlushOnEndOfFrame.md), then this will cause the counter's value to be reset to zero at the end of every frame. Otherwise, it will be reset to zero every time it is manually reported via its `Sample` method.
