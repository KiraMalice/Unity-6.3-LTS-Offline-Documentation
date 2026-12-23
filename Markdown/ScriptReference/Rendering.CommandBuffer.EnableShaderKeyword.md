---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.EnableShaderKeyword.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.EnableShaderKeyword.html"
source_sha256: 86dd131d974d97268aed17e9cae63e284aa438e4bfc8c3bf015cf09cc8354957
---

# [CommandBuffer](Rendering.CommandBuffer.md).EnableShaderKeyword

## Declaration

```csharp
public void EnableShaderKeyword(string keyword);
```

### Parameters

| Parameter | Description |
| --- | --- |
| keyword | Name of a global shader keyword to enable. |

### Description

Adds a command to enable a global keyword with a given name.

If a global keyword with the name you pass in does not exist, Unity creates one with that name when you call this function. To get all the global keywords that already exist, use [Shader.globalKeywords](Shader-globalKeywords.md). Note: it is more efficient to use [EnableKeyword](Rendering.CommandBuffer.EnableKeyword.md).  
  
Additional resources: [DisableShaderKeyword](Rendering.CommandBuffer.DisableShaderKeyword.md), [Shader.EnableKeyword](Shader.EnableKeyword.md).
