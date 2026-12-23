---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.LightUnit.Lumen.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.LightUnit.Lumen.html"
source_sha256: c9ffbba4e36ae79121bd07047ea7559e811bcf607c7a482f882a582f6212cd01
---

# [LightUnit](Rendering.LightUnit.md).Lumen

## Declaration

```csharp

```

### Description

The unit of luminous flux.

Describes the total amount of visible light that a light source emits in all directions. When you use this unit, the amount of visible light is independent of the source's size meaning the illumination level of a Scene does not change depending on the size of a light source. However, highlights that a light source produces dim as the area of the light source increases. This is because the same power is spread across a larger area.  
  
A light source that emits 1 candela of luminous intensity from an area of 1 steradian has a luminous flux of 1 lumen.  
  
Compatible light types: [LightType.Point](LightType.Point.md), [LightType.Spot](LightType.Spot.md), [LightType.Pyramid](LightType.Pyramid.md), [LightType.Rectangle](LightType.Rectangle.md), [LightType.Disc](LightType.Disc.md), [LightType.Tube](LightType.Tube.md).  
  
Additional resources: [Light.lightUnit](Light-lightUnit.md), [light component](../Manual/class-Light.md).
