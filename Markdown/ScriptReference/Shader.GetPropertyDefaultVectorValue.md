---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.GetPropertyDefaultVectorValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.GetPropertyDefaultVectorValue.html"
source_sha256: 3643630103aeb4b727ab86b872b451dc9e86c29b3b97eb96843a05a1b51b626c
---

# [Shader](Shader.md).GetPropertyDefaultVectorValue

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public Vector4 GetPropertyDefaultVectorValue(int propertyIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propertyIndex | The index of the shader property. |

### Description

Returns the default Vector4 value of the shader property at the specified index.

The shader property declaration block specifies the default value.  
  
If Unity cannot find a property at the specified index, the function throws an `ArgumentOutOfRangeException`.
If the property type is not Color or Vector, the function throws an `ArgumentException`.</description>
