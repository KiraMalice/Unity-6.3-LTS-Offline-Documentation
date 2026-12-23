---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsSettings-disableBuiltinCustomRenderTextureUpdate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsSettings-disableBuiltinCustomRenderTextureUpdate.html"
source_sha256: 77615e39a448e5f3089d41c3947ae97a1afa1f03775ff2ef76281908e7df33e8
---

# [GraphicsSettings](Rendering.GraphicsSettings.md).disableBuiltinCustomRenderTextureUpdate

## Declaration

```csharp
public static bool disableBuiltinCustomRenderTextureUpdate;
```

### Description

Disables the built-in update loop for Custom Render Textures, so that you can write your own update loop.

When this is set to true, Unity does not call internally CustomRenderTextureManager.Update, which in turn means that Unity does not call [CustomRenderTexture.Update](CustomRenderTexture.Update.md) on CustomRenderTextures. You can then implement your own update loop for CustomRenderTextures using CommandBuffers.  
  
When this is set to false, Unity calls CustomRenderTextureManager.Update, which in turn calls [CustomRenderTexture.Update](CustomRenderTexture.Update.md) on CustomRenderTextures. This is the default behavior.
