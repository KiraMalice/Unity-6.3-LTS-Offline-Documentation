---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableRenderContext.CreateRendererList.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableRenderContext.CreateRendererList.html"
source_sha256: a04148b284139552821b61233331964e299a8cb9e45cff38db0c2c8c10e2010e
---

# [ScriptableRenderContext](Rendering.ScriptableRenderContext.md).CreateRendererList

## Declaration

```csharp
public Rendering.RendererList CreateRendererList(Rendering.RendererUtils.RendererListDesc desc);
```

## Declaration

```csharp
public Rendering.RendererList CreateRendererList(ref Rendering.RendererListParams param);
```

### Parameters

| Parameter | Description |
| --- | --- |
| desc | A high level descriptor that represents the set of GameObjects the RendererList contains. |
| param | The parameters used to derive the set of GameObjects the RendererList contains. |

### Returns

**RendererList**
Returns a new RendererList based on the descriptor or parameters you pass in.

### Description

Creates a new renderers [RendererList](Rendering.RendererList.md).

A [RendererList](Rendering.RendererList.md) represents a set of visible GameObjects. To draw the GameObjects in a RendererList, add the [CommandBuffer.DrawRendererList](Rendering.CommandBuffer.DrawRendererList.md) command to a [CommandBuffer](Rendering.CommandBuffer.md).
