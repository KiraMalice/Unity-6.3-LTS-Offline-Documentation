---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.GetPropertyName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.GetPropertyName.html"
source_sha256: f09cba289f08603cb5272eeacea827af6658d063d52ede8b016ba4cf1cdb3546
---

# [Shader](Shader.md).GetPropertyName

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public string GetPropertyName(int propertyIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propertyIndex | The index of the shader property. |

### Description

Returns the name of the shader property at the specified index.

If Unity cannot find a property at the specified index, the function throws an `ArgumentOutOfRangeException`.
