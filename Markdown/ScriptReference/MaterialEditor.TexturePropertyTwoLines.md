---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.TexturePropertyTwoLines.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.TexturePropertyTwoLines.html"
source_sha256: 90a636634b874b30fcc20c6ddccc58f3615290b815c627b0227ea8dc3c6b965d
---

# [MaterialEditor](MaterialEditor.md).TexturePropertyTwoLines

## Declaration

```csharp
public Rect TexturePropertyTwoLines(GUIContent label,
MaterialProperty textureProp,
MaterialProperty extraProperty1,
GUIContent label2,
MaterialProperty extraProperty2);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | The label used for the texture property. |
| textureProp | The texture property. |
| extraProperty1 | First extra property inlined after the texture property. |
| label2 | Label for the second extra property (on a new line and indented). |
| extraProperty2 | Second property on a new line below the texture. |

### Returns

**Rect**
Returns the Rect used.

### Description

Method for showing a compact layout of properties.

The texture is shown using the mini thumbnail that fits on a single line. The first extra property is shown inlined after the texture property and the second extra property is shown below on a new line with it's own label.
Additional resources: [TexturePropertySingleLine](MaterialEditor.TexturePropertySingleLine.md), [ShaderGUI](ShaderGUI.md).
