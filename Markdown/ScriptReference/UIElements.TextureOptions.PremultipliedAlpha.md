---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TextureOptions.PremultipliedAlpha.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TextureOptions.PremultipliedAlpha.html"
source_sha256: acad50ac02ebb8688abfc6edc9b5876b48c162642e804039bbaab5afe4d5b173
---

# [TextureOptions](UIElements.TextureOptions.md).PremultipliedAlpha

## Declaration

```csharp

```

### Description

The texture content is alpha-premultiplied.

In premultiplied alpha, the RGB channels have been multiplied by the alpha channel. A typical source is a
RenderTexture that has had transparent geometry rendered to it using standard alpha blending
(e.g. Blend SrcAlpha OneMinusSrcAlpha), which stores premultiplied results. Some operations may require
converting to straight alpha by dividing RGB by alpha.
