---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerRecorder.Count.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerRecorder.Count.html"
source_sha256: 64ebcdb12c50f7f599befe0b1f610961cc46cbabf749cd3419725e8cae45536b
---

# [ProfilerRecorder](Unity.Profiling.ProfilerRecorder.md).Count

## Declaration

```csharp
public int Count;
```

### Description

Collected samples count.

Use to determine how many samples had been collected by the ProfilerRecorder.
Count is always >= 0 and < [Capacity](Unity.Profiling.ProfilerRecorder.Capacity.md).  
  
**Note:**
If recorder is created with [ProfilerRecorderOptions.WrapAroundWhenCapacityReached](Unity.Profiling.ProfilerRecorderOptions.WrapAroundWhenCapacityReached.md) the Count property determines the index of the next sample to be collected. You can look at it as a running index in a round-robin sample buffer. This is useful in use cases such as mapping data to the histogram texture.
