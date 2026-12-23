---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.GetPropertyTextureDefaultName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.GetPropertyTextureDefaultName.html"
source_sha256: ad942c8fa3efad8e04be040dc07cef8dd70946d24e124855abc9fd066256adbc
---

# [Shader](Shader.md).GetPropertyTextureDefaultName

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public string GetPropertyTextureDefaultName(int propertyIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propertyIndex | The index of the shader property. |

### Description

Returns the default Texture name of a [Texture](Rendering.ShaderPropertyType.Texture.md) shader property at the specified index.

If Unity cannot find a property at the specified index, the function throws an `ArgumentOutOfRangeException`.
If the property type is not Texture, the function throws an `ArgumentException`.
