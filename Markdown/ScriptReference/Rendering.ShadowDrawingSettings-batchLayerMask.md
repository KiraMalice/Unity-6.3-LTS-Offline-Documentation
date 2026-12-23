---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShadowDrawingSettings-batchLayerMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShadowDrawingSettings-batchLayerMask.html"
source_sha256: ff91358a078de63839ede6aa567538148b649fa75e7825bd043f89853fb0f7dd
---

# [ShadowDrawingSettings](Rendering.ShadowDrawingSettings.md).batchLayerMask

## Declaration

```csharp
public uint batchLayerMask;
```

### Description

Unity renders objects whose [BatchFilterSettings.batchLayer](Rendering.BatchFilterSettings-batchLayer.md) value is enabled in this bit mask.

Unity renders the object if you enable the [BatchFilterSettings.batchLayer](Rendering.BatchFilterSettings-batchLayer.md) value in this bit mask. You can use [BatchFilterSettings.batchLayer](Rendering.BatchFilterSettings-batchLayer.md) to specify a batch layer in each [BatchDrawRange](Rendering.BatchDrawRange.md).  
  
Objects that are not rendered using [BatchRendererGroup](Rendering.BatchRendererGroup.md) are in batch layer `0`, so you can use bit 0 of `batchLayerMask` to control whether they're included in this renderer list.
