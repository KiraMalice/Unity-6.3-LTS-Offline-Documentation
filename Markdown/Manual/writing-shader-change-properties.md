---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/writing-shader-change-properties.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/writing-shader-change-properties.html"
source_sha256: 5dc62397d87c9865e05109d1df3d4b405d4f01b841e54bef9bd827cd82163f64
---

# Adding material properties to shaders

Resources and techniques for adding properties to shaders that artists can use to create, edit, and share materials with different configurations.

| **Page** | **Description** |
| --- | --- |
| [Introduction to material properties](writing-shader-material-properties.md) | Understand how to add material properties, how material property values are provided to shaders, and the difference between serialized and runtime material properties. |
| [Add material properties](SL-PropertiesInPrograms.md) | To assign material properties to a Shader object in ShaderLab, use a `Properties` block inside a `Shader` block. |
| [Texture properties](material-properties-texture-properties.md) | Understand the extra properties Unity adds for texture. |
| [Access material properties in a script](writing-shader-use-material-properties-code.md) | Use the `MaterialProperty` API to access material properties. |
| [Set shader variables to material property values](writing-shader-use-material-properties.md) | Use material properties to set variables in ShaderLab code or in HLSL code. |
| [Control material properties in the Inspector window](writing-shader-display-types.md) | Use the `MaterialPropertyDrawer` API or a custom editor to expose material properties in the Inspector window of a material. |

## Additional resources

- [Properties block reference in ShaderLab](SL-Properties.md)
