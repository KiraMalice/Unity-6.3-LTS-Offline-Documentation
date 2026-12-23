---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerMarker.Begin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerMarker.Begin.html"
source_sha256: fc91f4b1c05cebafc8b29793fa8245fcaedcbe512ca79a2529db28d24616730e
---

# [ProfilerMarker](Unity.Profiling.ProfilerMarker.md).Begin

## Declaration

```csharp
public void Begin();
```

## Declaration

```csharp
public void Begin(Object contextUnityObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| contextUnityObject | Object associated with the operation. |

### Description

Begin profiling a piece of code marked with a custom name defined by this instance of [ProfilerMarker](Unity.Profiling.ProfilerMarker.md).

Always use [End](Unity.Profiling.ProfilerMarker.End.md) to close a started section of an instrumented code.  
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

[Begin](Unity.Profiling.ProfilerMarker.Begin.md) is conditionally compiled away using ConditionalAttribute.
Thus it will have zero overhead, when it is deployed in non-Development Build.  
  
Additional resources: [ProfilerMarker.End](Unity.Profiling.ProfilerMarker.End.md), [Recorder](Profiling.Recorder.md), [ProfilerCPU](../Manual/ProfilerCPU.md).
