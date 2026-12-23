---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.FrameDataView.GetSessionMetaDataCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.FrameDataView.GetSessionMetaDataCount.html"
source_sha256: 4071a0adecef94058355e66ba9a5e658bee9e9b9799a45b9f28390857fb53ac9
---

# [FrameDataView](Profiling.FrameDataView.md).GetSessionMetaDataCount

## Declaration

```csharp
public int GetSessionMetaDataCount(Guid id,
int tag);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Unique identifier associated with the data. |
| tag | Data stream index. |

### Returns

**int**
Returns count of metadata chunks.

### Description

Gets the total number of metadata chunks for each *id* and *tag* pair in the Profiler session.

Use the *GetSessionMetaDataCount* method to retrieve the total number of metadata arrays available in the session this frame occurred in.
Profiler data can contain frames from different sessions.  
  
When there are multiple [Profiler.EmitSessionMetaData](Profiling.Profiler.EmitSessionMetaData.md) calls in the same frame, it results in multiple metadata arrays that are associated with the frame for a given *id*, *tag* pair. This information can be used to write data to the stream in small portions, which reduces the amount of memory needed to hold generated data.  
  
Use *id* to identify the metadata from your project or package.  
Use *tag* to distinguish between different data streams.  
  
Additional resources: [GetSessionMetaData](Profiling.FrameDataView.GetSessionMetaData.md), [Profiler.EmitSessionMetaData](Profiling.Profiler.EmitSessionMetaData.md).
