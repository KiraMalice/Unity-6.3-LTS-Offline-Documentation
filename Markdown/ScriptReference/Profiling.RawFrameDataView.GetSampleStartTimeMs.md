---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.RawFrameDataView.GetSampleStartTimeMs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.RawFrameDataView.GetSampleStartTimeMs.html"
source_sha256: 7f88022f9b3a19a96d0167bce458e24fa0b12dbeb45cf7c2a28bb5c5296c2db7
---

# [RawFrameDataView](Profiling.RawFrameDataView.md).GetSampleStartTimeMs

## Declaration

```csharp
public double GetSampleStartTimeMs(int sampleIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sampleIndex | Index of the Profiler sample. |

### Returns

**double**
Returns sample start time in milliseconds.

### Description

Gets the start time of the sample. The amount of time is expressed in milliseconds.

The sample start time is a monotonous steady time, which Unity gets via the high frequency timer which is available on the target platform. Usually it represents the time since the machine started up.
