---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.TexturePropertyMiniThumbnail.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.TexturePropertyMiniThumbnail.html"
source_sha256: ca0b00a82713dab150508c3f1b0c01bb63b15fa0349072a9f5ad921daa62c073
---

# [MaterialEditor](MaterialEditor.md).TexturePropertyMiniThumbnail

## Declaration

```csharp
public Texture TexturePropertyMiniThumbnail(Rect position,
MaterialProperty prop,
string label,
string tooltip);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rect that this control should be rendered in. |
| label | Label for the field. |

### Returns

**Texture**
Returns total height used by this control.

### Description

Draw a property field for a texture shader property that only takes up a single line height.

The thumbnail is shown to the left of the label. Note for some textures it might use more vertical space than a single line height because of an additional information box.
