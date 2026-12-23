---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Canvas-vertexColorAlwaysGammaSpace.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Canvas-vertexColorAlwaysGammaSpace.html"
source_sha256: b00dca3470c9df97e7d4a36c32c47a5d78b7429908b0a0e452a80fd4f1b81b73
---

# [Canvas](Canvas.md).vertexColorAlwaysGammaSpace

## Declaration

```csharp
public bool vertexColorAlwaysGammaSpace;
```

### Description

Should the Canvas vertex color always be in gamma space before passing to the UI shaders in linear color space work flow.

Keeping the Canvas vertex color in gamma space will allow the gamma to linear conversion to happen in UI shaders, where colors have higher precision.
This enhances UI color precision in linear color space workflow, especially for darker colors.
Buit-in UI shaders include gamma to linear conversion. However, in custom UI shaders, user needs to provide gamma to linear conversion.
