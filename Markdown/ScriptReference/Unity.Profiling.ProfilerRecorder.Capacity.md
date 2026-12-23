---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerRecorder.Capacity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerRecorder.Capacity.html"
source_sha256: 2bd64e11b987b63cfce87a157d782c33e4b73af4e8250ab1b48f0cdd13fd3440
---

# [ProfilerRecorder](Unity.Profiling.ProfilerRecorder.md).Capacity

## Declaration

```csharp
public int Capacity;
```

### Description

Maximum amount of samples ProfilerRecorder can capture.

Shows the maximum amount of samples the ProfilerRecorder can capture. You can use this to set a maximum array size when you copy collected sample data with [CopyTo](Unity.Profiling.ProfilerRecorder.CopyTo.md) or [GetSample](Unity.Profiling.ProfilerRecorder.GetSample.md) methods.
