---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderGUI.ValidateMaterial.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderGUI.ValidateMaterial.html"
source_sha256: 90a85312f72ae6d752edacaccb97beab91853c59e0b46b1deba33fdf24638f01
---

# [ShaderGUI](ShaderGUI.md).ValidateMaterial

## Declaration

```csharp
public void ValidateMaterial(Material material);
```

### Parameters

| Parameter | Description |
| --- | --- |
| material | The material to validate. |

### Description

When the user loads a Material using this ShaderGUI into memory or changes a value in the Inspector, the Editor calls this method.

Use this method to ensure that when you import a Material or modify material properties in an Inspector, keywords and passes are enabled or disabled accordingly.
