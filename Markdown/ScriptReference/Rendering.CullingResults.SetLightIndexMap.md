---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CullingResults.SetLightIndexMap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CullingResults.SetLightIndexMap.html"
source_sha256: d5c9498c7eac8c4411c33aa66364dd3cfd18e04b82640f1d9340be2337d78947
---

# [CullingResults](Rendering.CullingResults.md).SetLightIndexMap

## Declaration

```csharp
public void SetLightIndexMap(NativeArray<int> lightIndexMap);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lightIndexMap | Array with light indices that map from [VisibleLight](Rendering.VisibleLight.md) to internal per-object light lists. |

### Description

If a [RenderPipeline](Rendering.RenderPipeline.md) sorts or otherwise modifies the [VisibleLight](Rendering.VisibleLight.md) list, an index remap will be necessary to properly make use of per-object light lists.

If an element of the array is set to -1, the light corresponding to that element will be disabled.
Additional resources:: [CullingResults.GetLightIndexMap](Rendering.CullingResults.GetLightIndexMap.md), [CullingResults](Rendering.CullingResults.md).
