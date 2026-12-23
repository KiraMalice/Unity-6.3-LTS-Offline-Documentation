---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerRecorder-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerRecorder-ctor.html"
source_sha256: f72a44ddd63c373bb4ea6adbe08977889ccdcba04b4cc9fb86fcc24c381455e6
---

# ProfilerRecorder Constructor

## Declaration

```csharp
public ProfilerRecorder(string categoryName,
string statName,
int capacity,
Unity.Profiling.ProfilerRecorderOptions options);
```

## Declaration

```csharp
public ProfilerRecorder(Unity.Profiling.ProfilerCategory category,
string statName,
int capacity,
Unity.Profiling.ProfilerRecorderOptions options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| categoryName | Profiler category name. |
| statName | Profiler marker or counter name. |
| capacity | Maximum amount of samples to be collected. |
| options | Profiler recorder options. |
| category | Profiler category identifier. |

### Description

Constructs ProfilerRecorder instance with a Profiler metric name and category.

Use to initialize ProfilerRecorder and associate it with a specific Profiler metric.  
  
By default, ProfilerRecorder does not start collecting data immediately. Use [ProfilerRecorderOptions.StartImmediately](Unity.Profiling.ProfilerRecorderOptions.StartImmediately.md) to enable collection together with ProfilerRecorder construction. Alternatively, use [Start](Unity.Profiling.ProfilerRecorder.Start.md) method after construction.  
  
If the [CurrentValue](Unity.Profiling.ProfilerRecorder.CurrentValue.md) is the only data you are interested in, you don't need to start ProfilerRecorder or allocate sample storage. In this case, use 0 as a `capacity` parameter when creating ProfilerRecorder.  
  
Using a negative number as a `capacity` parameter throws `ArgumentException`.  
  
For a list of built-in Profiler markers and counters available, refer to [Profiler markers reference](../Manual/profiler-markers.md) and [Profiler counters reference](../Manual/profiler-counters-reference.md).  
  
**Note:**  
ProfilerRecorder allocates memory and must be disposed when it is no longer needed.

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
        systemMemoryRecorder = new ProfilerRecorder(ProfilerCategory.Memory, "System Used Memory", 1, ProfilerRecorderOptions.Default | ProfilerRecorderOptions.StartImmediately);
        gcMemoryRecorder = new ProfilerRecorder(ProfilerCategory.Memory, "GC Reserved Memory", 1, ProfilerRecorderOptions.Default | ProfilerRecorderOptions.StartImmediately);
        mainThreadTimeRecorder = new ProfilerRecorder(ProfilerCategory.Internal, "Main Thread", 15);
        mainThreadTimeRecorder.Start();
    }

    void OnDisable()
    {
        systemMemoryRecorder.Dispose();
        gcMemoryRecorder.Dispose();
        mainThreadTimeRecorder.Dispose();
    }
}
```

Additional resources: [StartNew](Unity.Profiling.ProfilerRecorder.StartNew.md).

---

## Declaration

```csharp
public ProfilerRecorder(string statName,
int capacity,
Unity.Profiling.ProfilerRecorderOptions options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| statName | Profiler marker or counter name. |
| capacity | Maximum amount of samples to be collected. |
| options | Profiler recorder options. |

### Description

Constructs ProfilerRecorder instance with a Profiler metric name.

Use to initialize ProfilerRecorder with a metric name only.
Unity searches for the metric name across all categories, and as such, initialization is slower than if you specify a category.

---

## Declaration

```csharp
public ProfilerRecorder(Unity.Profiling.ProfilerCategory category,
char* statName,
int statNameLen,
int capacity,
Unity.Profiling.ProfilerRecorderOptions options);
```

## Declaration

```csharp
public ProfilerRecorder(Unity.Profiling.ProfilerMarker marker,
int capacity,
Unity.Profiling.ProfilerRecorderOptions options);
```

## Declaration

```csharp
public ProfilerRecorder(Unity.Profiling.LowLevel.Unsafe.ProfilerRecorderHandle statHandle,
int capacity,
Unity.Profiling.ProfilerRecorderOptions options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| category | Profiler category identifier. |
| statName | Profiler marker or counter name pointer. |
| statNameLen | Profiler marker or counter name length. |
| capacity | Maximum amount of samples to be collected. |
| options | Profiler recorder options. |
| marker | Profiler marker instance. |
| statHandle | Profiler recorder handle. |

### Description

Constructs ProfilerRecorder instance with a Profiler metric name pointer or other unsafe handles.
