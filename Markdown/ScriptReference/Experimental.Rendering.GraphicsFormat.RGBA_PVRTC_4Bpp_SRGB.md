---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsFormat.RGBA_PVRTC_4Bpp_SRGB.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsFormat.RGBA_PVRTC_4Bpp_SRGB.html"
source_sha256: 1807426c301d8eed603562841026b31caac0115e92e61663cc3563388cad0202
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsFormat](Experimental.Rendering.GraphicsFormat.md).RGBA\_PVRTC\_4Bpp\_SRGB

## Declaration

```csharp
Obsolete
```

### Description

A four-component, PVRTC compressed format where each 64-bit compressed texel block encodes a 4×4 rectangle of unsigned normalized RGBA texel data with the first 32 bits encoding alpha values followed by 32 bits encoding RGB values with sRGB nonlinear encoding applied.

**Note**: PVRTC format is deprecated. Use ASTC or ETC format instead.
