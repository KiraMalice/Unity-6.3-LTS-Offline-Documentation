---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CullingResults.GetLightIndexMap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CullingResults.GetLightIndexMap.html"
source_sha256: f538d071a864d1ab48039cbc8897dcb27ce8aa403c8aae32cd0fe6df1037000b
---

# [CullingResults](Rendering.CullingResults.md).GetLightIndexMap

## Declaration

```csharp
public NativeArray<int> GetLightIndexMap(Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| allocator | The allocator to use. |

### Returns

**NativeArray<int>**
Array of indices that map from [VisibleLight](Rendering.VisibleLight.md) indices to internal per-object light list indices.

### Description

If a [RenderPipeline](Rendering.RenderPipeline.md) sorts or otherwise modifies the [VisibleLight](Rendering.VisibleLight.md) list, an index remap will be necessary to properly make use of per-object light lists.

Additional resources:: [CullingResults.SetLightIndexMap](Rendering.CullingResults.SetLightIndexMap.md), [CullingResults](Rendering.CullingResults.md).
