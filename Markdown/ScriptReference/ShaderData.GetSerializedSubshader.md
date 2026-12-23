---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderData.GetSerializedSubshader.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderData.GetSerializedSubshader.html"
source_sha256: 02bfc1b7fa19d7244f715f088fa6652dc905b813cb609fa5eae18fa6b17838cc
---

# [ShaderData](ShaderData.md).GetSerializedSubshader

## Declaration

```csharp
public ShaderData.Subshader GetSerializedSubshader(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the serialized subshader. |

### Returns

**Subshader**
The associated serialized subshader or null if none exists.

### Description

Obtains the serialized subshader at the given index.
