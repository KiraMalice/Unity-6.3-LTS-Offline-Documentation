---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerRecorder.Start.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerRecorder.Start.html"
source_sha256: 2509be13123c46f72f8a01abf0169469f4415a56783d3b52348a6a67927d82ce
---

# [ProfilerRecorder](Unity.Profiling.ProfilerRecorder.md).Start

## Declaration

```csharp
public void Start();
```

### Description

Start data collection.

Newly constructed recorder is not collecting samples unless [ProfilerRecorderOptions.StartImmediately](Unity.Profiling.ProfilerRecorderOptions.StartImmediately.md) option is specified.
Use Start to attach ProfilerRecorder to the Profiler metric and start data collection.  
  
**Note:** Starting recorder which has 0 [Capacity](Unity.Profiling.ProfilerRecorder.Capacity.md) throws InvalidOperationException.

```csharp
using Unity.Profiling;
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    ProfilerRecorder mainThreadTimeRecorder;

    void OnEnable()
    {
        mainThreadTimeRecorder = new ProfilerRecorder(ProfilerCategory.Internal, "Main Thread", 15);
        mainThreadTimeRecorder.Start();
    }

    void OnDisable()
    {
        mainThreadTimeRecorder.Dispose();
    }
}
```

When you don't need data to be collected use [Stop](Unity.Profiling.ProfilerRecorder.Stop.md) to detach recorder from counter or marker. And [Dispose](Unity.Profiling.ProfilerRecorder.Dispose.md) to free unmanaged resources.
