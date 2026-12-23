---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CustomRenderTexture.GetDoubleBufferRenderTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CustomRenderTexture.GetDoubleBufferRenderTexture.html"
source_sha256: 41f8e908cd0d8d61dcd7c8a6b1505bdcfd2ba97fd4d1c647ffdbdb8c63a3075b
---

# [CustomRenderTexture](CustomRenderTexture.md).GetDoubleBufferRenderTexture

[Switch to Manual](../Manual/class-CustomRenderTexture.md "Go to CustomRenderTexture Component in the Manual")

## Declaration

```csharp
public RenderTexture GetDoubleBufferRenderTexture();
```

### Returns

**RenderTexture**
If CustomRenderTexture. doubleBuffered is true, this returns the Render Texture that this Custom Render Texture uses for double buffering. If CustomRenderTexture. doubleBuffered is false, this returns null.

### Description

Gets the Render Texture that this Custom Render Texture uses for double buffering.

Use this if you are implementing your own Custom Render Texture update loop for a Custom Render Texture that is double buffered.
Additional resources: Rendering.GraphicsSettings.disableBuiltinCustomRenderTextures, [CustomRenderTexture.doubleBuffered](CustomRenderTexture-doubleBuffered.md).
