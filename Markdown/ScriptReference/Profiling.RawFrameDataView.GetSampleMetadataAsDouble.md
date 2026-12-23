---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.RawFrameDataView.GetSampleMetadataAsDouble.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.RawFrameDataView.GetSampleMetadataAsDouble.html"
source_sha256: 88c35bbd251a4f756ec2ca6338e4ff0f7994814d64e22ddd1d29e55c7280dcd1
---

# [RawFrameDataView](Profiling.RawFrameDataView.md).GetSampleMetadataAsDouble

## Declaration

```csharp
public double GetSampleMetadataAsDouble(int sampleIndex,
int metadataIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sampleIndex | Index of the Profiler sample. |
| metadataIndex | Metadata index. |

### Returns

**double**
Returns double representation of sample metadata value.

### Description

Gets sample metadata value as double.

Use to obtain additional data associated with the sample. *metadataIndex* must be between 0 and [GetSampleMetadataCount](Profiling.RawFrameDataView.GetSampleMetadataCount.md).
