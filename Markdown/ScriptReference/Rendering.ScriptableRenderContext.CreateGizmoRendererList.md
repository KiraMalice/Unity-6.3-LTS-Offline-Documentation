---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableRenderContext.CreateGizmoRendererList.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableRenderContext.CreateGizmoRendererList.html"
source_sha256: 03dd82d4a554ff3754bf3063021f9a37a21961a213aa37eb2776d6b2ddc7f030
---

# [ScriptableRenderContext](Rendering.ScriptableRenderContext.md).CreateGizmoRendererList

## Declaration

```csharp
public Rendering.RendererList CreateGizmoRendererList(Camera camera,
Rendering.GizmoSubset gizmoSubset);
```

### Parameters

| Parameter | Description |
| --- | --- |
| camera | The camera that is used for rendering the Gizmo. |
| gizmoSubset | Specify how gizmos should be rendered. |

### Returns

**RendererList**
Returns a new RendererList based on the descriptor or parameters you pass in.

### Description

Creates a new Gizmo [RendererList](Rendering.RendererList.md).

A [RendererList](Rendering.RendererList.md) represents a set of draw commands. To draw the Gizmo in a RendererList, add the [CommandBuffer.DrawRendererList](Rendering.CommandBuffer.DrawRendererList.md) command to a [CommandBuffer](Rendering.CommandBuffer.md).
