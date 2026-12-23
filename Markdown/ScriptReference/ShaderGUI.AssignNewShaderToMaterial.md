---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderGUI.AssignNewShaderToMaterial.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderGUI.AssignNewShaderToMaterial.html"
source_sha256: 590f1165517cc651546b88e0de581a01aad489e3cb62dc3b79745c79508b7f1c
---

# [ShaderGUI](ShaderGUI.md).AssignNewShaderToMaterial

## Declaration

```csharp
public void AssignNewShaderToMaterial(Material material,
Shader oldShader,
Shader newShader);
```

### Parameters

| Parameter | Description |
| --- | --- |
| material | The material the newShader should be assigned to. |
| oldShader | Previous shader. |
| newShader | New shader to assign to the material. |

### Description

This method is called when a new shader has been selected for a Material.

Can be used for setting up the new shader based on state from the previous shader. Ensure to call *base.AssignNewShaderToMaterial* to actually set *material.shader*.
