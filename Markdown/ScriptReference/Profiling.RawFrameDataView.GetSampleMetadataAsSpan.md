---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.RawFrameDataView.GetSampleMetadataAsSpan.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.RawFrameDataView.GetSampleMetadataAsSpan.html"
source_sha256: cb3360be0d625b56ef2607849397062117c373831dccebcd03fb5e6f2d6aafbb
---

# [RawFrameDataView](Profiling.RawFrameDataView.md).GetSampleMetadataAsSpan

## Declaration

```csharp
public Span<T> GetSampleMetadataAsSpan(int sampleIndex,
int metadataIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sampleIndex | Index of the Profiler sample. |
| metadataIndex | Metadata index. |

### Returns

**Span<T>**
Returns Span<T> of the metadata associated with the sample.

### Description

Returns Span<T> representation of sample metadata.

Use to obtain additional data associated with the sample. *metadataIndex* must be between 0 and [GetSampleMetadataCount](Profiling.RawFrameDataView.GetSampleMetadataCount.md).
