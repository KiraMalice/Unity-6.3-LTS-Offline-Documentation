---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerMarker.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerMarker.html"
source_sha256: 699315bdacc06fe751892130b9be7dedae21974b7a2218bca86c1131071afde5
---

# ProfilerMarker

struct in
Unity.Profiling

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Performance marker used for profiling arbitrary code blocks.

Use *ProfilerMarker* to mark up script code blocks for the Profiler.  
The information produced by markers is displayed in the [CPU Profiler](../Manual/ProfilerCPU.md) and can be also captured with [Recorder](Profiling.Recorder.md). During development (in Editor and Development Players) this can help to get performance overview of different parts of game code and identify performance issues.

```csharp
using Unity.Profiling;

public class MySystemClass
{
    static readonly ProfilerMarker s_PreparePerfMarker = new ProfilerMarker("MySystem.Prepare");
    static readonly ProfilerMarker s_SimulatePerfMarker = new ProfilerMarker(ProfilerCategory.Ai, "MySystem.Simulate");

    public void UpdateLogic()
    {
        s_PreparePerfMarker.Begin();
        // ...
        s_PreparePerfMarker.End();

        using (s_SimulatePerfMarker.Auto())
        {
            // ...
        }
    }
}
```

*ProfilerMarker* represents a named profiler handle and is the most efficient way of profiling your code. It can be used in jobified code.  
Methods [Begin](Unity.Profiling.ProfilerMarker.Begin.md) and [End](Unity.Profiling.ProfilerMarker.End.md) are marked with ConditionalAttribute. They are conditionally compiled away and thus have zero overhead in non-Development (Release) builds.  
  
When Profiler collects instrumentation data, *ProfilerMarker* helps to reduce overhead and the amount of transferred data. [Profiler.BeginSample](Profiling.Profiler.BeginSample.md) transfers full string to the data stream while [ProfilerMarker.Begin](Unity.Profiling.ProfilerMarker.Begin.md) and [CustomSampler.Begin](Profiling.CustomSampler.Begin.md) only integer identifier of the marker.  
  
Also [ProfilerMarker.End](Unity.Profiling.ProfilerMarker.End.md) provides a context information to the [Recorder](Profiling.Recorder.md) making it possible to track timings of a marked code in Players.  
  
Additional resources: [Recorder](Profiling.Recorder.md).

### Properties

| Property | Description |
| --- | --- |
| [Handle](Unity.Profiling.ProfilerMarker.Handle.md) | Gets native handle of the ProfilerMarker. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ProfilerMarker](Unity.Profiling.ProfilerMarker-ctor.md) | Constructs a new performance marker for code instrumentation. |

### Public Methods

| Method | Description |
| --- | --- |
| [Auto](Unity.Profiling.ProfilerMarker.Auto.md) | Creates a helper struct for the scoped using blocks. |
| [Begin](Unity.Profiling.ProfilerMarker.Begin.md) | Begin profiling a piece of code marked with a custom name defined by this instance of ProfilerMarker. |
| [End](Unity.Profiling.ProfilerMarker.End.md) | End profiling a piece of code marked with a custom name defined by this instance of ProfilerMarker. |
