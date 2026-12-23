---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderData.Pass.HasShaderStage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderData.Pass.HasShaderStage.html"
source_sha256: fceb1f5649d8b3edccb8c0f78d77c7b7029431b9ae162a4fb8da28137ecc6db8
---

# [ShaderData.Pass](ShaderData.Pass.md).HasShaderStage

## Declaration

```csharp
public bool HasShaderStage(Rendering.ShaderType shaderType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shaderType | The shader stage to check. |

### Returns

**bool**
Returns true if the shader stage is present in the pass. Otherwise, returns false.

### Description

Checks whether this pass includes a shader stage.
