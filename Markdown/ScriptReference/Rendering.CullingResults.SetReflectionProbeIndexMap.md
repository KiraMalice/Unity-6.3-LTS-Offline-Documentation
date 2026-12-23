---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CullingResults.SetReflectionProbeIndexMap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CullingResults.SetReflectionProbeIndexMap.html"
source_sha256: 77d466f4c430cf97f89c57fde24fd9aa7a8e9f1938172a5b302ea4b9ba472546
---

# [CullingResults](Rendering.CullingResults.md).SetReflectionProbeIndexMap

## Declaration

```csharp
public void SetReflectionProbeIndexMap(NativeArray<int> lightIndexMap);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lightIndexMap | Array with reflection probe indices that map from [VisibleReflectionProbe](Rendering.VisibleReflectionProbe.md) to internal per-object reflection probe lists. |

### Description

If a [RenderPipeline](Rendering.RenderPipeline.md) sorts or otherwise modifies the [VisibleReflectionProbe](Rendering.VisibleReflectionProbe.md) list, an index remap will be necessary to properly make use of per-object reflection probe lists.

If an element of the array is set to -1, the reflection probe corresponding to that element will be disabled.
Additional resources:: [CullingResults.GetReflectionProbeIndexMap](Rendering.CullingResults.GetReflectionProbeIndexMap.md), [CullingResults](Rendering.CullingResults.md).
