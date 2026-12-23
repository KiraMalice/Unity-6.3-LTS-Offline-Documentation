---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.BuildSprite.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.BuildSprite.html"
source_sha256: 578bde44c4970444e4710b6f6c8b5301d10ba3a8a28dae827170ab9f891ca013
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).BuildSprite

## Declaration

```csharp
public static Sprite BuildSprite(List<Geometry> geoms,
float svgPixelsPerUnit,
Unity.VectorGraphics.VectorUtils.Alignment alignment,
Vector2 customPivot,
ushort gradientResolution,
bool flipYAxis);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geoms | The list of tessellated Geometry instances |
| svgPixelsPerUnit | How many SVG "pixels" map into a Unity unit |
| alignment | The position of the sprite origin |
| customPivot | If alignment is Alignment.Custom, customPivot is used to compute the sprite origin |
| gradientResolution | The maximum size of the texture holding gradient data |
| flipYAxis | True to have the positive Y axis to go downward. |

### Returns

**Sprite**
A new Sprite containing the provided geometry. The Sprite may have a texture if the geometry has any texture and/or gradients

### Description

Builds a sprite asset from a scene tessellation.

---

## Declaration

```csharp
public static Sprite BuildSprite(List<Geometry> geoms,
Rect rect,
float svgPixelsPerUnit,
Unity.VectorGraphics.VectorUtils.Alignment alignment,
Vector2 customPivot,
ushort gradientResolution,
bool flipYAxis);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geoms | The list of tessellated Geometry instances |
| rect | The position and size of the sprite geometry |
| svgPixelsPerUnit | How many SVG "pixels" map into a Unity unit |
| alignment | The position of the sprite origin |
| customPivot | If alignment is Alignment.Custom, customPivot is used to compute the sprite origin |
| gradientResolution | The maximum size of the texture holding gradient data |
| flipYAxis | True to have the positive Y axis to go downward. |

### Returns

**Sprite**
A new Sprite containing the provided geometry. The Sprite may have a texture if the geometry has any texture and/or gradients

### Description

Builds a sprite asset from a scene tessellation.
