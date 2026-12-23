---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.PixelPerfectRendering-pixelSnapSpacing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.PixelPerfectRendering-pixelSnapSpacing.html"
source_sha256: 14412059fb3672499acbfee4f989bcdeefb87ac4e451314ba78364a53c103535
---

# [PixelPerfectRendering](U2D.PixelPerfectRendering.md).pixelSnapSpacing

## Declaration

```csharp
public static float pixelSnapSpacing;
```

### Description

To achieve a pixel perfect render, Sprites must be displaced to discrete positions at render time. This value defines the minimum distance between these positions. This doesn’t affect the GameObject's transform position.

By default, a Sprite can be moved freely along all axes of the world space. By setting this property to a non-zero positive value, Sprite movement will always appear displaced to multiples of this value at render time.  
  
For a pixel perfect render, this value should be set to the size of a single on-screen pixel. Calculate this value with [Camera.orthographicSize](Camera-orthographicSize.md) \* 2.0 / [Camera.pixelHeight](Camera-pixelHeight.md) , when viewing the world space through the Orthographic Camera.  
  
This property is to be used together with the PixelPerfectCamera component for complete configuration of pixel perfect rendering.
