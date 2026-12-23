---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableRenderContext.CullShadowCasters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableRenderContext.CullShadowCasters.html"
source_sha256: adc21e9740c0bc443633153ddc7e86de522fef81078b93b64c920e5cc68812ab
---

# [ScriptableRenderContext](Rendering.ScriptableRenderContext.md).CullShadowCasters

## Declaration

```csharp
public void CullShadowCasters(Rendering.CullingResults cullingResults,
Rendering.ShadowCastersCullingInfos infos);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cullingResults | Culling results to use. |
| infos | Shadow casters culling information. |

### Description

Performs shadow casters culling for all the visible lights.

This function schedules the shadow casters culling jobs. It is recommended to call this function as early as possible so that there is more room for the culling jobs to execute in the background. If you call this function, the fields Rendering.ShadowDrawingSettings.splitData and Rendering.ShadowDrawingSettings.projectionType are ignored by Unity. Those fields are already provided via [ShadowCastersCullingInfos](Rendering.ShadowCastersCullingInfos.md) and then stored internally so that Unity can reuse them as needed.
