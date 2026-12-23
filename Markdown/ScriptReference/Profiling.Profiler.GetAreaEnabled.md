---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.GetAreaEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.GetAreaEnabled.html"
source_sha256: 5ca2c9b80be77f9c239ec0ec71d17e510ce2ce276c7648e8d804e8d63cd843c1
---

# [Profiler](Profiling.Profiler.md).GetAreaEnabled

## Declaration

```csharp
public static bool GetAreaEnabled(Profiling.ProfilerArea area);
```

### Parameters

| Parameter | Description |
| --- | --- |
| area | Which area you want to check the state of. |

### Returns

**bool**
Returns whether or not a given [ProfilerArea](Profiling.ProfilerArea.md) is currently enabled.

### Description

Returns whether or not a given [ProfilerArea](Profiling.ProfilerArea.md) is currently enabled.

Enabled areas emit stats and samples. Each enabled area adds to the profiler overhead.
To disable an area, either close the corresponding chart in the [ProfilerWindow](ProfilerWindow.md) or call [Profiler.SetAreaEnabled](Profiling.Profiler.SetAreaEnabled.md).
