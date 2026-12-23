---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.PassHasKeyword.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.PassHasKeyword.html"
source_sha256: f44239080d6bb3719142a6bc7c97efe632a6206ce66e2cc37fbac7dec856ef0a
---

# [ShaderUtil](ShaderUtil.md).PassHasKeyword(Shader,Rendering.PassIdentifier,Rendering.LocalKeyword)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| s | The shader the Pass belongs to. |
| passIdentifier | The identifier of a Pass within the given shader. |
| keyword | The local shader keyword to check. |

### Returns

**void**
Returns true if the keyword is valid for the given Pass. Otherwise, returns false. If the [PassIdentifier](Rendering.PassIdentifier.md) you use is invalid, this function returns false and Unity displays an error in the Console window.

### Description

Checks whether a local shader keyword is valid for a Pass within a particular shader.

Additional resources: [Pass](../Manual/SL-Pass.md).

---

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| s | The shader the Pass belongs to. |
| passIdentifier | The identifier of a Pass within the given shader. |
| keyword | The local shader keyword to check. |
| shaderType | The shader stage of the given pass. |

### Returns

**void**
Returns true if the keyword is valid for the given shader stage of the Pass. Otherwise, returns false. If the [PassIdentifier](Rendering.PassIdentifier.md) you use is invalid, this function returns false and Unity displays an error in the Console window.

### Description

Checks whether a local shader keyword is valid for a particular shader stage of a Pass within a particular shader.

Additional resources: [Pass](../Manual/SL-Pass.md).

---

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| s | The shader the Pass belongs to. |
| passIdentifier | The identifier of a Pass within the given shader. |
| keyword | The local shader keyword to check. |
| shaderType | The shader stage of the given pass. |
| shaderCompilerPlatform | The shader compiler platform to check against. |

### Returns

**void**
Returns true if the keyword is valid for the given shader stage of the Pass for the given ShaderCompilerPlatform. Otherwise, returns false. If the [PassIdentifier](Rendering.PassIdentifier.md) you use is invalid, this function returns false and Unity displays an error in the Console window.

### Description

Checks whether a local shader keyword is valid for a particular shader stage of a Pass within a particular shader for the given shader compiler platform.

Some shader compiler platforms combine several shader stages in one. This method overload ensures that correct data is returned for all shader compiler platforms.  
  
Additional resources: [Pass](../Manual/SL-Pass.md).
