---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CullingResults.GetReflectionProbeIndexMap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CullingResults.GetReflectionProbeIndexMap.html"
source_sha256: abecd2bc89c77c3399788eb7e6c7f3281e758d4e62669c571820f647b2f1585b
---

# [CullingResults](Rendering.CullingResults.md).GetReflectionProbeIndexMap

## Declaration

```csharp
public NativeArray<int> GetReflectionProbeIndexMap(Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| allocator | The allocator to use. |

### Returns

**NativeArray<int>**
Array of indices that map from [VisibleReflectionProbe](Rendering.VisibleReflectionProbe.md) indices to internal per-object reflection probe list indices.

### Description

If a [RenderPipeline](Rendering.RenderPipeline.md) sorts or otherwise modifies the [VisibleReflectionProbe](Rendering.VisibleReflectionProbe.md) list, an index remap will be necessary to properly make use of per-object reflection probe lists.

Additional resources:: [CullingResults.SetReflectionProbeIndexMap](Rendering.CullingResults.SetReflectionProbeIndexMap.md), [CullingResults](Rendering.CullingResults.md).
