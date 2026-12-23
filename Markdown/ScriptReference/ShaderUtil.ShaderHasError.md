---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.ShaderHasError.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.ShaderHasError.html"
source_sha256: e6027f50cebc70dea9f12f16fba8f3bd262493c0ae9539f512c06368fea26f70
---

# [ShaderUtil](ShaderUtil.md).ShaderHasError

## Declaration

```csharp
public static bool ShaderHasError(Shader shader);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shader | The shader to check for compilation errors. |

### Returns

**bool**
Returns true if the shader has any compilation errors. Otherwise, returns false.

### Description

Checks if a shader has any compilation errors. Ignores warnings.
