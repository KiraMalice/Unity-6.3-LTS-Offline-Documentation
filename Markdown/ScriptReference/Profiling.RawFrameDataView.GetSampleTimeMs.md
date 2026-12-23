---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.RawFrameDataView.GetSampleTimeMs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.RawFrameDataView.GetSampleTimeMs.html"
source_sha256: e3e7f02623d9bf2985ae7b3ff7e83d2d58b2ba3b6fa62cad771b37a1b98bcf73
---

# [RawFrameDataView](Profiling.RawFrameDataView.md).GetSampleTimeMs

## Declaration

```csharp
public float GetSampleTimeMs(int sampleIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sampleIndex | Index of the Profiler sample. |

### Returns

**float**
Returns sample duration in milliseconds.

### Description

Gets the duration of sample. The amount of time is expressed in milliseconds.
