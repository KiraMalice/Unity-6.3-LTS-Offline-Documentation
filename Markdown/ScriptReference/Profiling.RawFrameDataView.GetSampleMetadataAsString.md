---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.RawFrameDataView.GetSampleMetadataAsString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.RawFrameDataView.GetSampleMetadataAsString.html"
source_sha256: 9d6144b546a5cfae141845fc66076fc645c0edf54db5fcc6ba1ce317efdadca1
---

# [RawFrameDataView](Profiling.RawFrameDataView.md).GetSampleMetadataAsString

## Declaration

```csharp
public string GetSampleMetadataAsString(int sampleIndex,
int metadataIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sampleIndex | Index of the Profiler sample. |
| metadataIndex | Metadata index. |

### Returns

**string**
Returns string representation of sample metadata value.

### Description

Gets sample metadata value as string.

Use to obtain additional data associated with the sample. *metadataIndex* must be between 0 and [GetSampleMetadataCount](Profiling.RawFrameDataView.GetSampleMetadataCount.md).
