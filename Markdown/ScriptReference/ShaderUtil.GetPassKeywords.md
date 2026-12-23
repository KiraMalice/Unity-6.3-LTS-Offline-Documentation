---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.GetPassKeywords.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.GetPassKeywords.html"
source_sha256: c27008bed028842f4ed4e44e37cc1a39c32a64d2b1d4860cb68775e9c35d9419
---

# [ShaderUtil](ShaderUtil.md).GetPassKeywords

## Declaration

```csharp
public static LocalKeyword[] GetPassKeywords(Shader s,
ref Rendering.PassIdentifier passIdentifier);
```

### Parameters

| Parameter | Description |
| --- | --- |
| s | The shader the Pass belongs to. |
| passIdentifier | The identifier of a Pass within the given shader. |

### Returns

**LocalKeyword[]**
Returns an array of LocalKeywords that are valid for the Pass you identify. If the [PassIdentifier](Rendering.PassIdentifier.md) you use is invalid, this function returns an empty array and Unity displays an error in the Console window.

### Description

Gets the local shader keywords that are valid for a Pass within a particular shader.

Additional resources: [Pass](../Manual/SL-Pass.md).

---

## Declaration

```csharp
public static LocalKeyword[] GetPassKeywords(Shader s,
ref Rendering.PassIdentifier passIdentifier,
Rendering.ShaderType shaderType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| s | The shader the Pass belongs to. |
| passIdentifier | The identifier of a Pass within the given shader. |
| shaderType | The shader stage of the given Pass. |

### Returns

**LocalKeyword[]**
Returns an array of LocalKeywords that are valid for the given [shader stage](Rendering.ShaderType.md) of the Pass you identify. If the [PassIdentifier](Rendering.PassIdentifier.md) you use is invalid, this function returns an empty array and Unity displays an error in the Console window. If the shader stage doesn't exist in the pass, this function returns an empty array.

### Description

Gets the local shader keywords that are valid for a specified shader stage of a Pass within a particular shader.

Additional resources: [Pass](../Manual/SL-Pass.md), [ShaderType](Rendering.ShaderType.md).
