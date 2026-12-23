---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineAsset-terrainBrushPassIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineAsset-terrainBrushPassIndex.html"
source_sha256: 2519e4d08d6231ce16b18ca890326f83508dbe1be404d3fd268fe84af2e6c962
---

# [RenderPipelineAsset](Rendering.RenderPipelineAsset.md).terrainBrushPassIndex

## Declaration

```csharp
public int terrainBrushPassIndex;
```

### Returns

**int**
Queue index.

### Description

The render index for the terrain brush in the editor.

When rendering terrain the brush used is rendered at a specific queue, this indicates the queue that should be used in the given render pipeline.
