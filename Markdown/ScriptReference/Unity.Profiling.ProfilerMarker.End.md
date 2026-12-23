---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerMarker.End.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerMarker.End.html"
source_sha256: 324ec8b946102a0ac98fb604ecca2eda9ece947d9279b18a70bf9b3ba261bcb7
---

# [ProfilerMarker](Unity.Profiling.ProfilerMarker.md).End

## Declaration

```csharp
public void End();
```

### Description

End profiling a piece of code marked with a custom name defined by this instance of [ProfilerMarker](Unity.Profiling.ProfilerMarker.md).

Always use [Begin](Unity.Profiling.ProfilerMarker.Begin.md) to start a section of an instrumented code.  
Code marked with [Begin](Unity.Profiling.ProfilerMarker.Begin.md) and [End](Unity.Profiling.ProfilerMarker.End.md) will show up in the Profiler hierarchy.
Use [Recorder](Profiling.Recorder.md) to obtain per-frame timings in the Player.  
  
**Note:** Both [Begin](Unity.Profiling.ProfilerMarker.Begin.md) and [End](Unity.Profiling.ProfilerMarker.End.md) are thread safe and can be used in jobified code.

```csharp
using Unity.Profiling;

public class MySystemClass
{
    static ProfilerMarker s_PreparePerfMarker = new ProfilerMarker("MySystem.Prepare");

    public void UpdateLogic()
    {
        s_PreparePerfMarker.Begin();
        // ...
        s_PreparePerfMarker.End();
    }
}
```

[End](Unity.Profiling.ProfilerMarker.End.md) is conditionally compiled away using ConditionalAttribute.
Thus it will have zero overhead, when it is deployed in non-Development Build.  
  
Additional resources: [ProfilerMarker.Begin](Unity.Profiling.ProfilerMarker.Begin.md), [Recorder](Profiling.Recorder.md), [ProfilerCPU](../Manual/ProfilerCPU.md).
