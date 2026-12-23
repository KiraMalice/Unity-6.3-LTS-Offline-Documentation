---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.GetPropertyTextureDimension.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.GetPropertyTextureDimension.html"
source_sha256: d860091d96dae2fd3a30a9ee819b1c938e49b1f2a927167278f9609ff4e91529
---

# [Shader](Shader.md).GetPropertyTextureDimension

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public Rendering.TextureDimension GetPropertyTextureDimension(int propertyIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propertyIndex | The index of the shader property. |

### Description

Returns the [TextureDimension](Rendering.TextureDimension.md) of a [Texture](Rendering.ShaderPropertyType.Texture.md) shader property at the specified index.

If Unity cannot find a property at the specified index, the function throws an `ArgumentOutOfRangeException`.
If the property type is not Texture, the function throws an `ArgumentException`.
