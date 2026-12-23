---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.RawFrameDataView.GetSampleMetadataAsFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.RawFrameDataView.GetSampleMetadataAsFloat.html"
source_sha256: 04d205a51a743dad913107a2383a96a2e77058a189fdf9b72dbae495911fa3d5
---

# [RawFrameDataView](Profiling.RawFrameDataView.md).GetSampleMetadataAsFloat

## Declaration

```csharp
public float GetSampleMetadataAsFloat(int sampleIndex,
int metadataIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sampleIndex | Index of the Profiler sample. |
| metadataIndex | Metadata index. |

### Returns

**float**
Returns float representation of sample metadata value.

### Description

Gets sample metadata value as float.

Use to obtain additional data associated with the sample. *metadataIndex* must be between 0 and [GetSampleMetadataCount](Profiling.RawFrameDataView.GetSampleMetadataCount.md).
