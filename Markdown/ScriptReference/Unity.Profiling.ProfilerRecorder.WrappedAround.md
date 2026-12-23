---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerRecorder.WrappedAround.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerRecorder.WrappedAround.html"
source_sha256: 16ed214a9f3e6eec8608eae76fb1c7fda46e96e97bb3f9d0556a3134e8a15ccc
---

# [ProfilerRecorder](Unity.Profiling.ProfilerRecorder.md).WrappedAround

## Declaration

```csharp
public bool WrappedAround;
```

### Description

Indicates if ProfilerRecorder capacity has been exceeded.

Returns true if ProfilerRecorder capacity has been exceeded and WrapAroundWhenCapacityReached had been specified.  
  
If ProfilerRecorder is created with [ProfilerRecorderOptions.WrapAroundWhenCapacityReached](Unity.Profiling.ProfilerRecorderOptions.WrapAroundWhenCapacityReached.md) the Count property determines the index of the next sample to be collected. You can look at it as a running index in a round-robin sample buffer. This is useful in use cases such as mapping data to the histogram texture.
