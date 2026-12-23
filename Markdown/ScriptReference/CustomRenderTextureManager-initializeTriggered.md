---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CustomRenderTextureManager-initializeTriggered.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CustomRenderTextureManager-initializeTriggered.html"
source_sha256: 520ed96e43fd7e8ff55dd7240cc34e6a8460135ce6580c600a14d361dc4e43fc
---

# [CustomRenderTextureManager](CustomRenderTextureManager.md).initializeTriggered

## Declaration

```csharp

```

### Description

Unity raises this event when [CustomRenderTexture.Initialize](CustomRenderTexture.Initialize.md) is called.

Use this event to keep track of CustomRenderTexture initialization. This is useful if you are writing your own CustomRenderTexture update loop.
Additional resources: Rendering.GraphicsSettings.disableBuiltinCustomRenderTextures.
