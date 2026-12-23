---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FontRenderingMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FontRenderingMode.html"
source_sha256: 6213f6922c0416e0f5b9a2eacf1e90cef4b01580bf5db337b4f57321621a070e
---

# FontRenderingMode

enumeration

## Declaration

```csharp

```

### Description

Font rendering mode constants for TrueTypeFontImporter.

### Properties

| Property | Description |
| --- | --- |
| [Smooth](FontRenderingMode.Smooth.md) | Use Anti-Aliased Font rendering. When using dynamic fonts, this is the mode which is fastest in rendering font textures. |
| [HintedSmooth](FontRenderingMode.HintedSmooth.md) | Use Anti-Aliased Font rendering with hinting. This forces character lines to run along pixel boundaries. |
| [HintedRaster](FontRenderingMode.HintedRaster.md) | Use hinted font rendering without anti-aliasing. This is the crispest font rendering option, and may be most readable for small font sizes. |
| [OSDefault](FontRenderingMode.OSDefault.md) | Use the OS default font rendering mode. This mode is only available for dynamic fonts, as static fonts are generated at build time. |
