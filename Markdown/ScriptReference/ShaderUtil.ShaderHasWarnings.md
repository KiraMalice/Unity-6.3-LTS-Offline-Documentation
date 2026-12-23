---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.ShaderHasWarnings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.ShaderHasWarnings.html"
source_sha256: 37e09ce494854d83799eaf8fb2d761769b69ffdca672301bda9c1d1ee7d759aa
---

# [ShaderUtil](ShaderUtil.md).ShaderHasWarnings

## Declaration

```csharp
public static bool ShaderHasWarnings(Shader shader);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shader | The shader to check for compilation warnings. |

### Returns

**bool**
Returns true if the shader has any compilation warnings. Otherwise, returns false.

### Description

Checks if a shader has any compilation warnings. Ignores errors.
