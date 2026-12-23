---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableRenderContext.CreateWireOverlayRendererList.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableRenderContext.CreateWireOverlayRendererList.html"
source_sha256: f769abcf3deb40310488d023c40e38fd439491bc8049fe2a32059dcc6889065d
---

# [ScriptableRenderContext](Rendering.ScriptableRenderContext.md).CreateWireOverlayRendererList

## Declaration

```csharp
public Rendering.RendererList CreateWireOverlayRendererList(Camera camera);
```

### Parameters

| Parameter | Description |
| --- | --- |
| camera | The camera that is used for rendering the WireOverlay. |

### Returns

**RendererList**
Returns a new RendererList based on the settings you pass in.

### Description

Creates a new WireOverlay [RendererList](Rendering.RendererList.md).

A [RendererList](Rendering.RendererList.md) represents a set of draw commands. To draw the WireOverlay in a RendererList, add the [CommandBuffer.DrawRendererList](Rendering.CommandBuffer.DrawRendererList.md) command to a [CommandBuffer](Rendering.CommandBuffer.md).
