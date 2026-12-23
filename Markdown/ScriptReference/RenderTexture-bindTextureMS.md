---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture-bindTextureMS.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture-bindTextureMS.html"
source_sha256: 4ca9d24815085936ae3cfdead0663188e232e46dea1a2bd6da7995dedca635db
---

# [RenderTexture](RenderTexture.md).bindTextureMS

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
public bool bindTextureMS;
```

### Description

If true and [antiAliasing](RenderTexture-antiAliasing.md) is greater than 1, the render texture will not be resolved by default. Use this if the render texture needs to be bound as a multisampled texture in a shader.
