---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerMarker.Auto.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerMarker.Auto.html"
source_sha256: fbdba97732e225264c7f807e7705366757a7c02e3f9f01433852381c5c221506
---

# [ProfilerMarker](Unity.Profiling.ProfilerMarker.md).Auto

## Declaration

```csharp
public Unity.Profiling.ProfilerMarker.AutoScope Auto();
```

### Returns

**AutoScope**
IDisposable struct which calls [Begin](Unity.Profiling.ProfilerMarker.Begin.md) and [End](Unity.Profiling.ProfilerMarker.End.md) automatically.

### Description

Creates a helper struct for the scoped **using** blocks.

[Begin](Unity.Profiling.ProfilerMarker.Begin.md) is called in the constructor and [End](Unity.Profiling.ProfilerMarker.End.md) in the *Dispose* method.  
  
**Note:** [Auto](Unity.Profiling.ProfilerMarker.Auto.md) is thread safe and can be used in jobified code.

```csharp
using Unity.Profiling;

public class MySystemClass
{
    static ProfilerMarker s_SimulatePerfMarker = new ProfilerMarker("MySystem.Simulate");

    public void UpdateLogic()
    {
        using (s_SimulatePerfMarker.Auto())
        {
            // ...
        }
    }
}
```
