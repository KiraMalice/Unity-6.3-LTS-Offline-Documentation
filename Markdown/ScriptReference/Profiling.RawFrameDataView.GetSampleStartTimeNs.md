---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.RawFrameDataView.GetSampleStartTimeNs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.RawFrameDataView.GetSampleStartTimeNs.html"
source_sha256: a778fc17db5162d16a977d61be1e7cb626c97533e87c1643e9ed8d4493d2faac
---

# [RawFrameDataView](Profiling.RawFrameDataView.md).GetSampleStartTimeNs

## Declaration

```csharp
public ulong GetSampleStartTimeNs(int sampleIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sampleIndex | Index of the Profiler sample. |

### Returns

**ulong**
Returns sample start time in nanoseconds.

### Description

Gets the start time of the sample. The amount of time is expressed in nanoseconds.

The sample start time is a monotonous steady time, which Unity gets via the high frequency timer which is available on the target platform. Usually it represents the time since the machine started up.
