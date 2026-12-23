---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableRenderContext.CreateUIOverlayRendererList.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableRenderContext.CreateUIOverlayRendererList.html"
source_sha256: 21e50a234c786e2f5ee1b3eff8c4b90dbf41420b56bfee84a632b9535a44c7e3
---

# [ScriptableRenderContext](Rendering.ScriptableRenderContext.md).CreateUIOverlayRendererList

## Declaration

```csharp
public Rendering.RendererList CreateUIOverlayRendererList(Camera camera);
```

## Declaration

```csharp
public Rendering.RendererList CreateUIOverlayRendererList(Camera camera,
Rendering.UISubset uiSubset);
```

### Parameters

| Parameter | Description |
| --- | --- |
| camera | The camera that is used for rendering the UIOverlay. |
| uiSubset | The [UISubset](Rendering.UISubset.md) to be rendered. |

### Returns

**RendererList**
Returns a new RendererList based on the settings you pass in.

### Description

Creates a new UIOverlay [RendererList](Rendering.RendererList.md).

A [RendererList](Rendering.RendererList.md) represents a set of draw commands. To draw the UIOverlay in a RendererList, add the [CommandBuffer.DrawRendererList](Rendering.CommandBuffer.DrawRendererList.md) command to a [CommandBuffer](Rendering.CommandBuffer.md).
