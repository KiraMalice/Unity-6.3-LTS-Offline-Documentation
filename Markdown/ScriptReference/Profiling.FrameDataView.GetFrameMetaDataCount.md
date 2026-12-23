---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.FrameDataView.GetFrameMetaDataCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.FrameDataView.GetFrameMetaDataCount.html"
source_sha256: 8c8ecd141cafd291fb71e334a331c01badc97a0a5f69ab70cddf28b42b88a329
---

# [FrameDataView](Profiling.FrameDataView.md).GetFrameMetaDataCount

## Declaration

```csharp
public int GetFrameMetaDataCount(Guid id,
int tag);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Project or package identifier. |
| tag | Data stream index. |

### Returns

**int**
Returns count of metadata chunks.

### Description

Gets the total number of metadata chunks for each *id* and *tag* pair in the frame.

Use the *GetSessionMetaDataCount* method to retrieve the total number of metadata arrays available in this session.  
  
When there are multiple [Profiler.EmitFrameMetaData](Profiling.Profiler.EmitFrameMetaData.md) calls in the same frame, it results in multiple metadata arrays that are associated with the frame for a given *id*, *tag* pair. This information can be used to write data to the stream in small portions, which reduces the amount of memory needed to hold generated data.  
  
Use *id* to identify the metadata from your project or package.  
Use *tag* to distinguish between different data streams.  
  
Additional resources: [GetFrameMetaData](Profiling.FrameDataView.GetFrameMetaData.md), [Profiler.EmitFrameMetaData](Profiling.Profiler.EmitFrameMetaData.md).
