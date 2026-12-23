---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.GetPropertyDefaultFloatValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.GetPropertyDefaultFloatValue.html"
source_sha256: 0c384b3b1d4399aef4b77171e9101140fa2a4a66572127e6b5231ecf5b10ef1c
---

# [Shader](Shader.md).GetPropertyDefaultFloatValue

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public float GetPropertyDefaultFloatValue(int propertyIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propertyIndex | The index of the shader property. |

### Description

Returns the default float value of the shader property at the specified index.

The shader property declaration block specifies the default value.  
  
If Unity cannot find a property at the specified index, the function throws an `ArgumentOutOfRangeException`.
If the property type is not Float or Range, the function throws an `ArgumentException`.
