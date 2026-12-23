---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchRendererGroup.OnFinishedCulling.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchRendererGroup.OnFinishedCulling.html"
source_sha256: b957ff500779f098e4a09d574e1dad9c32f433830086fad34ab2697e74e8ebf5
---

# [BatchRendererGroup](Rendering.BatchRendererGroup.md).OnFinishedCulling

## Declaration

```csharp
public delegate void OnFinishedCulling(IntPtr customCullingResult);
```

### Parameters

| Parameter | Description |
| --- | --- |
| customCullingResult | An optional pointer to custom culling result data that you can pass through BatchCullingOutput. |

### Description

Finished culling callback function.

For more information, see [BatchRendererGroup](../Manual/batch-renderer-group.md).
