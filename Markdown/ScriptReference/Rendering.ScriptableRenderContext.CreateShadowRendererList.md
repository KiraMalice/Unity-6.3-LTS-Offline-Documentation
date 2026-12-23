---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableRenderContext.CreateShadowRendererList.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableRenderContext.CreateShadowRendererList.html"
source_sha256: b1469c488c50940c9e626316a3aaf5416df22148fd6f990c0f1a4c742a74bfe0
---

# [ScriptableRenderContext](Rendering.ScriptableRenderContext.md).CreateShadowRendererList

## Declaration

```csharp
public Rendering.RendererList CreateShadowRendererList(ref Rendering.ShadowDrawingSettings settings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| settings | The settings used to derive the set of GameObjects the RendererList contains when drawing shadows. |

### Returns

**RendererList**
Returns a new RendererList based on the settings you pass in.

### Description

Creates a new shadow [RendererList](Rendering.RendererList.md).

A [RendererList](Rendering.RendererList.md) represents a set of visible GameObjects. To draw the GameObjects in a RendererList, add the [CommandBuffer.DrawRendererList](Rendering.CommandBuffer.DrawRendererList.md) command to a [CommandBuffer](Rendering.CommandBuffer.md).
