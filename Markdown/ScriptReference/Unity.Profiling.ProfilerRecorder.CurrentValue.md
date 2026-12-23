---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerRecorder.CurrentValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerRecorder.CurrentValue.html"
source_sha256: 82b183a3bb1960281e461b709faa8384c822e0242f93c674d4fc984124b7f7db
---

# [ProfilerRecorder](Unity.Profiling.ProfilerRecorder.md).CurrentValue

## Declaration

```csharp
public long CurrentValue;
```

### Description

Gets current value of the Profiler metric.

Use to obtain immediate profiler counter value or marker timing.
If the current value is the only data you are interested in, there is no need to start ProfilerRecorder or allocate sample storage. In this case use 0 as a capacity parameter when creating ProfilerRecorder.

```csharp
using UnityEngine;
using Unity.Profiling;

public class Example
{
    public static void LogCurrentSystemMemoryUsage()
    {
        var systemMemoryRecorder = new ProfilerRecorder(ProfilerCategory.Memory, "System Used Memory", 0);
        Debug.Log("System Used Memory (bytes): " + systemMemoryRecorder.CurrentValue);
    }
}
```

Use *CurrentValue* to retrieve timings of a code tagged with [ProfilerMarker.Auto](Unity.Profiling.ProfilerMarker.Auto.md).

```csharp
using UnityEngine;
using Unity.Profiling;

public class Example
{
    static readonly ProfilerMarker k_MyMarker = new ProfilerMarker(ProfilerCategory.Scripts, "MyMarker");

    public static void TimeSynchronousMethodWithMarkers()
    {
        using (var recorder = ProfilerRecorder.StartNew(ProfilerCategory.Scripts, "MyMarker"))
        {
            using (k_MyMarker.Auto())
            {
                // ...
            }

            Debug.Log("MyMarker total time, ns:  " + recorder.CurrentValue);
        }
    }
}
```

**Note:**
  
[Stop](Unity.Profiling.ProfilerRecorder.Stop.md) resets *CurrentValue* to zero.
