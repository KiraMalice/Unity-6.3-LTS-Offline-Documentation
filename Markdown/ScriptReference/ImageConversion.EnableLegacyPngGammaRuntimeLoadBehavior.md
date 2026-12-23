---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ImageConversion.EnableLegacyPngGammaRuntimeLoadBehavior.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ImageConversion.EnableLegacyPngGammaRuntimeLoadBehavior.html"
source_sha256: 6b73fe36c2b3f0098d55603654782c99f05acb04cb17dcad57208ee9dc4b52de
---

# [ImageConversion](ImageConversion.md).EnableLegacyPngGammaRuntimeLoadBehavior

## Declaration

```csharp
public static bool EnableLegacyPngGammaRuntimeLoadBehavior;
```

### Description

Enables legacy PNG runtime import behavior.

In previous versions of Unity, texture data from all PNG
textures containing a gAMA block was returned in gamma 2.0 space. If you want to retain
this old behavior, for example when working with older projects that dynamically load
textures using [ImageConversion.LoadImage](ImageConversion.LoadImage.md) or `Texture2D.LoadImage`, set this flag to `true`.
