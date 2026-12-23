---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.GetPropertyDefaultIntValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.GetPropertyDefaultIntValue.html"
source_sha256: 4936be72a748df848e2c7ba49e1be07b9c739c93b969c73cfebc6cecb4a18349
---

# [Shader](Shader.md).GetPropertyDefaultIntValue

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public int GetPropertyDefaultIntValue(int propertyIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propertyIndex | The index of the shader property. |

### Description

Returns the default int value of the shader property at the specified index.

The shader property declaration block specifies the default value.  
  
If Unity cannot find a property at the specified index, the function throws an `ArgumentOutOfRangeException`.
If the property type is not Int, the function throws an `ArgumentException`.
