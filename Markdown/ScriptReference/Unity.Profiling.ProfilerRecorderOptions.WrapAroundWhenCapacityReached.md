---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerRecorderOptions.WrapAroundWhenCapacityReached.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerRecorderOptions.WrapAroundWhenCapacityReached.html"
source_sha256: c3b6d358f48e52006350dd7e9a036814f4dff6be1aa71e8459f1e6366cd0266f
---

# [ProfilerRecorderOptions](Unity.Profiling.ProfilerRecorderOptions.md).WrapAroundWhenCapacityReached

## Declaration

```csharp

```

### Description

Use to allow sample value overwrite when ProfilerRecorder capacity is exceeded.

If you create a `ProfilerRecorder` with [ProfilerRecorderOptions.WrapAroundWhenCapacityReached](Unity.Profiling.ProfilerRecorderOptions.WrapAroundWhenCapacityReached.md), the [ProfilerRecorder.Count](Unity.Profiling.ProfilerRecorder.Count.md) property determines the index of the next sample to be collected. It acts like a running index in a round-robin sample buffer. This is useful in use cases such as mapping data to the histogram texture.  
  
Additional resources: [ProfilerRecorderSample](Unity.Profiling.ProfilerRecorderSample.md).
