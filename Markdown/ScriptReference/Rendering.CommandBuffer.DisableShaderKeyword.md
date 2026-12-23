---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.DisableShaderKeyword.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.DisableShaderKeyword.html"
source_sha256: 4452e3d8f30c1213bd96d980fefa2bdc5d80781ad31afa09651555d702f17e79
---

# [CommandBuffer](Rendering.CommandBuffer.md).DisableShaderKeyword

## Declaration

```csharp
public void DisableShaderKeyword(string keyword);
```

### Parameters

| Parameter | Description |
| --- | --- |
| keyword | Name of a global keyword to disable. |

### Description

Adds a command to disable a global shader keyword with a given name.

It is more efficient to use [DisableKeyword](Rendering.CommandBuffer.DisableKeyword.md).  
  
Additional resources: [EnableShaderKeyword](Rendering.CommandBuffer.EnableShaderKeyword.md), [EnableKeyword](Rendering.CommandBuffer.EnableKeyword.md), [Shader.DisableKeyword](Shader.DisableKeyword.md).
