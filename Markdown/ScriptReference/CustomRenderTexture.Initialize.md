---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CustomRenderTexture.Initialize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CustomRenderTexture.Initialize.html"
source_sha256: 61a1276500c5accce43a1de49d41cad6c99f5bab45a89011b23d65a27c3ed556
---

# [CustomRenderTexture](CustomRenderTexture.md).Initialize

[Switch to Manual](../Manual/class-CustomRenderTexture.md "Go to CustomRenderTexture Component in the Manual")

## Declaration

```csharp
public void Initialize();
```

### Description

Initializes the Custom Render Texture at the start of the next frame. Unity calls /Initialise()/ before /[CustomRenderTexture.Update](CustomRenderTexture.Update.md)/.

You can use /initialize()/ to reset a Custom Render Texture or to execute two passes after each other, where one occurs in /initialize()/ and the other in /[CustomRenderTexture.Update](CustomRenderTexture.Update.md)/.
When you call /initialize ()/, Unity uses the settings the Custom Render Texture has when Unity renders it. This means if you call /intialize()/ more than once when you have changed settings between calls, Unity runs the initialize render multiple times with the last settings you applied.
Additional resources: [Custom Render Textures](../Manual/class-CustomRenderTexture.md).
