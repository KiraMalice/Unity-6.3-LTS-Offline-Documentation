---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerRecorder.StartNew.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerRecorder.StartNew.html"
source_sha256: f074b881d8c2b8ea9c3e4c33f7ef6369ed820423f18930a27b6a904d7b22b873
---

# [ProfilerRecorder](Unity.Profiling.ProfilerRecorder.md).StartNew

## Declaration

```csharp
public static Unity.Profiling.ProfilerRecorder StartNew(Unity.Profiling.ProfilerCategory category,
string statName,
int capacity,
Unity.Profiling.ProfilerRecorderOptions options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| category | Profiler category. |
| statName | Profiler marker or counter name. |
| capacity | Maximum amount of samples to be collect. Must be greater than 0. |
| options | ProfilerRecorder options. |

### Returns

**ProfilerRecorder**
Returns new enabled recorder instance.

### Description

Initialize a new instance of ProfilerRecorder and start data collection.

For a list of built-in Profiler markers available,
see the User Manual documentation on [Common Profiler markers](../Manual/profiler-markers.md).  
  
**Note:** *capacity* paramether must be greater than 0, otherwise StartNew throws an exception.

```csharp
using Unity.Profiling;
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    ProfilerRecorder systemMemoryRecorder;
    ProfilerRecorder gcMemoryRecorder;
    ProfilerRecorder mainThreadTimeRecorder;

    void OnEnable()
    {
        systemMemoryRecorder = ProfilerRecorder.StartNew(ProfilerCategory.Memory, "System Used Memory");
        gcMemoryRecorder = ProfilerRecorder.StartNew(ProfilerCategory.Memory, "GC Reserved Memory");
        mainThreadTimeRecorder = ProfilerRecorder.StartNew(ProfilerCategory.Internal, "Main Thread", 15);
    }

    void OnDisable()
    {
        systemMemoryRecorder.Dispose();
        gcMemoryRecorder.Dispose();
        mainThreadTimeRecorder.Dispose();
    }
}
```

Additional resources: [ctor](Unity.Profiling.ProfilerRecorder-ctor.md).

---

## Declaration

```csharp
public static Unity.Profiling.ProfilerRecorder StartNew(Unity.Profiling.ProfilerMarker marker,
int capacity,
Unity.Profiling.ProfilerRecorderOptions options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| capacity | Maximum amount of samples to be collected. Must be greater than 0. |
| options | Profiler recorder options. |
| marker | Profiler marker instance. |

### Returns

**ProfilerRecorder**
Returns new enabled recorder instance.

### Description

Initialize a new instance of ProfilerRecorder for ProfilerMarker and start data collection.

Additional resources:: [ProfilerMarker](Unity.Profiling.ProfilerMarker.md).
