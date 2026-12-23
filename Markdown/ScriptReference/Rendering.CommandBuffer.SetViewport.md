---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetViewport.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetViewport.html"
source_sha256: f42296ceae719bb272fce1dbe4d52cc12c37397f2216831d25871cdba7eeb936
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetViewport

## Declaration

```csharp
public void SetViewport(Rect pixelRect);
```

### Parameters

| Parameter | Description |
| --- | --- |
| pixelRect | Viewport rectangle in pixel coordinates. |

### Description

Add a command to set the rendering viewport.

By default after render target changes the viewport is set to encompass the whole render target.
This command can be used to limit further rendering to the specified pixel rectangle.  
  
Additional resources: [SetRenderTarget](Rendering.CommandBuffer.SetRenderTarget.md).
