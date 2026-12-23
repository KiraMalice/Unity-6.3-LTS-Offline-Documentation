---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler-areaCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler-areaCount.html"
source_sha256: 2a43e8d9bea8a3008d6666071715d098856d7efbb31b7d0231cbff5f0e869001
---

# [Profiler](Profiling.Profiler.md).areaCount

## Declaration

```csharp
public static int areaCount;
```

### Description

The number of [Profiler Areas](Profiling.ProfilerArea.md) that you can profile.

This number is build constant right now, as [ProfilerArea](Profiling.ProfilerArea.md) is an enum. Try not to rely on it staying the same throughout the lifetime of the editor instance though, as this is prone to change in the future.
