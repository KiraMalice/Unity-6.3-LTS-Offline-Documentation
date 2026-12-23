---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.GetPropertyNameId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.GetPropertyNameId.html"
source_sha256: b96c1deb24b40a39bf29297208949eada3ff99b1d902b510fe9a04c2933b1c17
---

# [Shader](Shader.md).GetPropertyNameId

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public int GetPropertyNameId(int propertyIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propertyIndex | The index of the shader property. |

### Description

Returns the nameId of the shader property at the specified index.

If Unity cannot find a property at the specified index, the function throws an `ArgumentOutOfRangeException`.
