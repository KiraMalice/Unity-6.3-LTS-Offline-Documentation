---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchRendererGroup.OnPerformCulling.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchRendererGroup.OnPerformCulling.html"
source_sha256: 40ccf56e1474cb33ae7c9c62a19d38b76fa04d9b2ad234de988d9511f283394e
---

# [BatchRendererGroup](Rendering.BatchRendererGroup.md).OnPerformCulling

## Declaration

```csharp
public delegate Unity.Jobs.JobHandle OnPerformCulling(Rendering.BatchRendererGroup rendererGroup,
Rendering.BatchCullingContext cullingContext,
Rendering.BatchCullingOutput cullingOutput,
IntPtr userContext);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rendererGroup | The [BatchRendererGroup](Rendering.BatchRendererGroup.md) to cull. |
| cullingContext | Provides read-only information about the culling request (like visibility culling planes) that the callback can use to determine visible instances. |
| cullingOutput | The target that the callback should write resulting draw commands. |
| userContext | An optional pointer to custom data that you can associate with the BatchRendererGroup. |

### Description

Culling callback function.

For more information, see [BatchRendererGroup](../Manual/batch-renderer-group.md).
