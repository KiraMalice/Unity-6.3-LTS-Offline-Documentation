---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.RawFrameDataView.GetSampleTimeNs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.RawFrameDataView.GetSampleTimeNs.html"
source_sha256: 8416f161098f043c2d7c55ae054281e480a1b53a450a8c560a3f2bd28e094c89
---

# [RawFrameDataView](Profiling.RawFrameDataView.md).GetSampleTimeNs

## Declaration

```csharp
public ulong GetSampleTimeNs(int sampleIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sampleIndex | Index of the Profiler sample. |

### Returns

**ulong**
Returns sample duration in nanoseconds.

### Description

Gets the duration of sample. The amount of time is expressed in nanoseconds.
