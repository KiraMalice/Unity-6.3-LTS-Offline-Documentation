---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.GetDependency.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.GetDependency.html"
source_sha256: c1ae86239155f76598933b982e43456bf901ff64d37f3c5b04ffeb6047a38d9b
---

# [Shader](Shader.md).GetDependency

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public Shader GetDependency(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the dependency to query. |

### Description

Returns the dependency shader.

The shader source file lists dependency shaders in the "DependencyName" = "ShaderName" format.
