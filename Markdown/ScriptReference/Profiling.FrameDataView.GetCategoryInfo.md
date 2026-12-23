---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.FrameDataView.GetCategoryInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.FrameDataView.GetCategoryInfo.html"
source_sha256: d06ac55787a76ebed715d6c218db87de8c484599a378de424fba612d7d146879
---

# [FrameDataView](Profiling.FrameDataView.md).GetCategoryInfo

## Declaration

```csharp
public Profiling.ProfilerCategoryInfo GetCategoryInfo(ushort id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The ID for the Category. |

### Returns

**ProfilerCategoryInfo**
Returns a ProfilerCategoryInfo struct based on the supplied ID. If the ID doesn't exist, an exception is thrown.

### Description

Gets the Profiler category information for a given category ID.
