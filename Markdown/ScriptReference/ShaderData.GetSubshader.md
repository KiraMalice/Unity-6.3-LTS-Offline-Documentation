---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderData.GetSubshader.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderData.GetSubshader.html"
source_sha256: c43039a9bf3b8554c97691d0465d5a6923ff287a923c4838782e3413dd722f98
---

# [ShaderData](ShaderData.md).GetSubshader

## Declaration

```csharp
public ShaderData.Subshader GetSubshader(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the subshader. |

### Returns

**Subshader**
The associated runtime subshader or null if none exists.

### Description

Obtains the runtime subshader at the given index.
