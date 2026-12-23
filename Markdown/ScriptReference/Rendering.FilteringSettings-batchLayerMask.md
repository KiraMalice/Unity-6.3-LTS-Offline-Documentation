---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.FilteringSettings-batchLayerMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.FilteringSettings-batchLayerMask.html"
source_sha256: 33d925977cbd5f0b8a1048835125b77ffe07a20656b3157566d8f1b30b49ac8f
---

# [FilteringSettings](Rendering.FilteringSettings.md).batchLayerMask

## Declaration

```csharp
public uint batchLayerMask;
```

### Description

Represents which [BatchRendererGroup](Rendering.BatchRendererGroup.md) batch layers to enable for rendering.

Unity renders the object if you enable the [BatchFilterSettings.batchLayer](Rendering.BatchFilterSettings-batchLayer.md) value in this bit mask. You can use [BatchFilterSettings.batchLayer](Rendering.BatchFilterSettings-batchLayer.md) to specify a batch layer in each [BatchDrawRange](Rendering.BatchDrawRange.md).  
  
Objects that are not rendered using [BatchRendererGroup](Rendering.BatchRendererGroup.md) are in batch layer `0`, so you can use bit 0 of `batchLayerMask` to control whether they're included in this renderer list.
