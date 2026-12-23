---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.TextureScaleOffsetProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.TextureScaleOffsetProperty.html"
source_sha256: e09fef9eab2d34b9c254c2d51e19687c92757c81a974bcdc39469805015f6312
---

# [MaterialEditor](MaterialEditor.md).TextureScaleOffsetProperty

## Declaration

```csharp
public float TextureScaleOffsetProperty(Rect position,
MaterialProperty property);
```

## Declaration

```csharp
public float TextureScaleOffsetProperty(Rect position,
MaterialProperty property,
bool partOfTexturePropertyControl);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rect to draw this control in. |
| property | Property to draw. |
| partOfTexturePropertyControl | If this control should be rendered under large texture property control use 'true'. If this control should be shown seperately use 'false'. |

### Description

Draws tiling and offset properties for a texture.

---

## Declaration

```csharp
public static Vector4 TextureScaleOffsetProperty(Rect position,
Vector4 scaleOffset);
```

## Declaration

```csharp
public static Vector4 TextureScaleOffsetProperty(Rect position,
Vector4 scaleOffset,
bool partOfTexturePropertyControl);
```

### Description

TODO.
