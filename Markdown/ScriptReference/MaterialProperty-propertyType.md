---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialProperty-propertyType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialProperty-propertyType.html"
source_sha256: 88992638288debf3cf763278a4e65d6e3f1569cd0f8525fac6138431757263c8
---

# [MaterialProperty](MaterialProperty.md).propertyType

## Declaration

```csharp
public Rendering.ShaderPropertyType propertyType;
```

### Description

The type of the property.

Material properties can be textures, colors, floats and so on. Depending on the type, use [textureValue](MaterialProperty-textureValue.md), [colorValue](MaterialProperty-colorValue.md), [vectorValue](MaterialProperty-vectorValue.md) or [floatValue](MaterialProperty-floatValue.md) to access the property value.
