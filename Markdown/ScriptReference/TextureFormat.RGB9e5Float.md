---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureFormat.RGB9e5Float.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureFormat.RGB9e5Float.html"
source_sha256: ef7f8777474b2ece7b2700d3b49692ffc2a026f8f6600fcd841f17769f04d392
---

# [TextureFormat](TextureFormat.md).RGB9e5Float

## Declaration

```csharp

```

### Description

RGB HDR format, with 9 bit mantissa per channel and a 5 bit shared exponent.

Three partial-precision floating-point numbers encoded into a single 32-bit value all sharing the same 5-bit exponent (variant of s10e5, which is sign bit, 10-bit mantissa, and 5-bit biased(15) exponent). There is no sign bit, and there is a shared 5-bit biased(15) exponent and a 9-bit mantissa for each channel. RGB9e5Float is implemented for Direct3D 11, Direct3D 12, Xbox One, Playstation 4, OpenGL 3.0+, metal and Vulkan. The format is used for Precomputed Enlighten Realtime Global Illumination textures on supported platforms.  
  
Additional resources: [Texture2D.format](Texture2D-format.md), [texture assets](../Manual/Textures.md).
