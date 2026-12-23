---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.GetPropertyDescription.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.GetPropertyDescription.html"
source_sha256: 774dfc56c305243179b41c455ff91a26a7a05adb0e0a8a01051f33bd3d9f019d
---

# [Shader](Shader.md).GetPropertyDescription

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public string GetPropertyDescription(int propertyIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propertyIndex | The index of the shader property. |

### Description

Returns the description string of the shader property at the specified index.

If Unity cannot find a property at the specified index, the function throws an `ArgumentOutOfRangeException`.
