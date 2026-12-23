---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.GetPropertyType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.GetPropertyType.html"
source_sha256: d2a021762b7c4dc22377d8edfa8962f649533e3aa3c0996fb25279bfb6b9385a
---

# [Shader](Shader.md).GetPropertyType

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public Rendering.ShaderPropertyType GetPropertyType(int propertyIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propertyIndex | The index of the shader property. |

### Description

Returns the [ShaderPropertyType](Rendering.ShaderPropertyType.md) of the property at the specified index.

If Unity cannot find a property at the specified index, the function throws an `ArgumentOutOfRangeException`.
