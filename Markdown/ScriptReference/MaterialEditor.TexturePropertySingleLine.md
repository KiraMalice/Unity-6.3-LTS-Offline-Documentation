---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.TexturePropertySingleLine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.TexturePropertySingleLine.html"
source_sha256: fecb72fe3367f57e0a3c54f2ea70cbcfddf943353f849f5149456e95efb68c44
---

# [MaterialEditor](MaterialEditor.md).TexturePropertySingleLine

## Declaration

```csharp
public Rect TexturePropertySingleLine(GUIContent label,
MaterialProperty textureProp);
```

## Declaration

```csharp
public Rect TexturePropertySingleLine(GUIContent label,
MaterialProperty textureProp,
MaterialProperty extraProperty1);
```

## Declaration

```csharp
public Rect TexturePropertySingleLine(GUIContent label,
MaterialProperty textureProp,
MaterialProperty extraProperty1,
MaterialProperty extraProperty2);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | The label used for the texture property. |
| textureProp | The texture property. |
| extraProperty1 | First optional property inlined after the texture property. |
| extraProperty2 | Second optional property inlined after the extraProperty1. |

### Returns

**Rect**
Returns the Rect used.

### Description

Method for showing a texture property control with additional inlined properites.

This method can be used if multiple controls is wanted on the same line. The texture is shown using the mini thumbnail. Usefull for compact representation of properties of up to three material properties.
Additional resources: [TexturePropertyTwoLines](MaterialEditor.TexturePropertyTwoLines.md), [ShaderGUI](ShaderGUI.md).
