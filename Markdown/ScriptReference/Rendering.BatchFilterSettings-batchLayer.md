---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchFilterSettings-batchLayer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchFilterSettings-batchLayer.html"
source_sha256: c52e80742e9b9136ffbf90280d5aaabc48653b2afff55e986ea9186436a253fd
---

# [BatchFilterSettings](Rendering.BatchFilterSettings.md).batchLayer

## Declaration

```csharp
public byte batchLayer;
```

### Description

The batch layer to use for draw commands in this draw range.

Use `batchLayer` to control which ranges Unity draws in a renderer list or shadow renderer list, based on [FilteringSettings.batchLayerMask](Rendering.FilteringSettings-batchLayerMask.md) or [ShadowDrawingSettings.batchLayerMask](Rendering.ShadowDrawingSettings-batchLayerMask.md).  
  
Objects that are not rendered using [BatchRendererGroup](Rendering.BatchRendererGroup.md) are in batch layer `0`.
