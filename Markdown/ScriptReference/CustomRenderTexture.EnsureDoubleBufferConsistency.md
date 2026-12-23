---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CustomRenderTexture.EnsureDoubleBufferConsistency.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CustomRenderTexture.EnsureDoubleBufferConsistency.html"
source_sha256: 4654b755e2e0aa0f38917d876179c115cb2f3b7575ec1c3806b34474c0391145
---

# [CustomRenderTexture](CustomRenderTexture.md).EnsureDoubleBufferConsistency

[Switch to Manual](../Manual/class-CustomRenderTexture.md "Go to CustomRenderTexture Component in the Manual")

## Declaration

```csharp
public void EnsureDoubleBufferConsistency();
```

### Description

Updates the internal Render Texture that a Custom Render Texture uses for double buffering, so that it matches the size and format of the Custom Render Texture.

Use this if you are implementing your own Custom Render Texture update loop for a Custom Render Texture that is double buffered. Unity does this automatically as part of the built-in Custom Render Texture update loop.
Additional resources: Rendering.GraphicsSettings.disableBuiltinCustomRenderTextures, [CustomRenderTexture.doubleBuffered](CustomRenderTexture-doubleBuffered.md).
