---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchFilterSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchFilterSettings.html"
source_sha256: e94869709148be2cdfd50f7bf09fd4b5c40d19e91bc0e68b5304082a0060cc11
---

# BatchFilterSettings

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Represents settings that Unity applies to draw commands in this [draw range](Rendering.BatchDrawRange.md).

For more information, see [BatchRendererGroup](../Manual/batch-renderer-group.md).

### Properties

| Property | Description |
| --- | --- |
| [allDepthSorted](Rendering.BatchFilterSettings-allDepthSorted.md) | Indicates whether all draw commands in the current draw range have the BatchDrawCommandFlags.HasSortingPosition flag set. |
| [batchLayer](Rendering.BatchFilterSettings-batchLayer.md) | The batch layer to use for draw commands in this draw range. |
| [layer](Rendering.BatchFilterSettings-layer.md) | The layer to use for draw commands in this draw range. |
| [motionMode](Rendering.BatchFilterSettings-motionMode.md) | Specifies how to generate motion vectors in this draw range. |
| [receiveShadows](Rendering.BatchFilterSettings-receiveShadows.md) | Indicates whether instances from draw commands in this draw range should receive shadows. |
| [rendererPriority](Rendering.BatchFilterSettings-rendererPriority.md) | The sorting priority to use for draw commands in this draw range. |
| [renderingLayerMask](Rendering.BatchFilterSettings-renderingLayerMask.md) | The rendering layer mask to use for draw commands in this draw range. |
| [sceneCullingMask](Rendering.BatchFilterSettings-sceneCullingMask.md) | Use this bit mask to discard the draw commands in a particular context. A draw command is not discarded if the expression (1 << layer) & sceneCullingMask is true. This field is typically used when rendering Editor previews. |
| [shadowCastingMode](Rendering.BatchFilterSettings-shadowCastingMode.md) | Specifies how instances from the draw commands in this draw range cast shadows. |
| [staticShadowCaster](Rendering.BatchFilterSettings-staticShadowCaster.md) | Indicates whether instances from the draw commands in this draw range render into cached shadow maps. |
