---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.RawFrameDataView.GetSampleMetadataAsInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.RawFrameDataView.GetSampleMetadataAsInt.html"
source_sha256: 9c50d46b06d4e38c68b3dda47c222da1a81552dd3f4a7c217af38a55f7c9a4c3
---

# [RawFrameDataView](Profiling.RawFrameDataView.md).GetSampleMetadataAsInt

## Declaration

```csharp
public int GetSampleMetadataAsInt(int sampleIndex,
int metadataIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sampleIndex | Index of the Profiler sample. |
| metadataIndex | Metadata index. |

### Returns

**int**
Returns integer representation of sample metadata value.

### Description

Gets sample metadata value as integer.

Use to obtain additional data associated with the sample. *metadataIndex* must be between 0 and [GetSampleMetadataCount](Profiling.RawFrameDataView.GetSampleMetadataCount.md).
