---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.TexturePropertyWithHDRColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.TexturePropertyWithHDRColor.html"
source_sha256: 6a18a23b5216aaec502d2118914b31298bc4f81aa6e5561221e0d911c7996941
---

# [MaterialEditor](MaterialEditor.md).TexturePropertyWithHDRColor

## Declaration

```csharp
public Rect TexturePropertyWithHDRColor(GUIContent label,
MaterialProperty textureProp,
MaterialProperty colorProperty,
bool showAlpha);
```

## Declaration

```csharp
Obsolete 


public Rect TexturePropertyWithHDRColor(GUIContent label,
MaterialProperty textureProp,
MaterialProperty colorProperty,
ColorPickerHDRConfig hdrConfig,
bool showAlpha);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | The label used for the texture property. |
| textureProp | The texture property. |
| colorProperty | The color property (will be treated as a HDR color). |
| showAlpha | If false then the alpha channel information will be hidden in the GUI. |

### Returns

**Rect**
Return the Rect used.

### Description

Method for showing a texture property control with a HDR color field and its color brightness float field.

The texture is shown using the mini thumbnail. Usefull for compact representation of a texture and a HDR color.
Additional resources: [TexturePropertySingleLine](MaterialEditor.TexturePropertySingleLine.md), [ShaderGUI](ShaderGUI.md).
