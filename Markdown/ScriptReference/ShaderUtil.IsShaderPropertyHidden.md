---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.IsShaderPropertyHidden.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.IsShaderPropertyHidden.html"
source_sha256: 6d4e370c1f7eb0a614391d791feab20e101abb65311b20fb998a3ea2f14b3fc5
---

**Method group is Obsolete**

# [ShaderUtil](ShaderUtil.md).IsShaderPropertyHidden

## Declaration

```csharp
Obsolete 


public static bool IsShaderPropertyHidden(Shader s,
int propertyIdx);
```

### Parameters

| Parameter | Description |
| --- | --- |
| s | The shader to check against. |
| propertyIdx | The property index to use. |

### Description

Returns true if the shader propery at index `propertyIdx` is hidden with the `[HideInInspector]` attribute in the shader code.
