---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.GetPropertyFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.GetPropertyFlags.html"
source_sha256: dc33c01dfd6e0e9cdb0fa854f84279b02112a9d1b10d69d5204d8ca11de47ecb
---

# [Shader](Shader.md).GetPropertyFlags

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public Rendering.ShaderPropertyFlags GetPropertyFlags(int propertyIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propertyIndex | The index of the shader property. |

### Description

Returns the [ShaderPropertyFlags](Rendering.ShaderPropertyFlags.md) of the shader property at the specified index.

If Unity cannot find a property at the specified index, the function throws an `ArgumentOutOfRangeException`.
