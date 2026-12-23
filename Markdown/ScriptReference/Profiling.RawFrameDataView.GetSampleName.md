---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.RawFrameDataView.GetSampleName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.RawFrameDataView.GetSampleName.html"
source_sha256: 9d19c81d6b95b826ec6d441fd7dc04b6ad4b1d624ae3e86b0d2361d1573484e0
---

# [RawFrameDataView](Profiling.RawFrameDataView.md).GetSampleName

## Declaration

```csharp
public string GetSampleName(int sampleIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sampleIndex | Index of the Profiler sample. |

### Returns

**string**
Returns sample name. Returns *null* if sample index is invalid.

### Description

Gets the name of the specific sample.

**Note:** *GetSampleName* allocates string when called. Use [GetSampleMarkerId](Profiling.RawFrameDataView.GetSampleMarkerId.md) to avaoid allocations for simple lookups.
