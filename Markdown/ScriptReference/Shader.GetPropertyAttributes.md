---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.GetPropertyAttributes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.GetPropertyAttributes.html"
source_sha256: 590afae820a35e8e7fa8cf8f8bcbfcee24aa632be216d619ef7c8abb671fad34
---

# [Shader](Shader.md).GetPropertyAttributes

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public string[] GetPropertyAttributes(int propertyIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propertyIndex | The index of the shader property. |

### Description

Returns an array of strings containing attributes of the shader property at the specified index.

Attributes are names enclosed inside a pair of brackets that appear before the property declaration, for example, "[HideInInspector]". The function returns an empty array if there is no attribute specified for the property.  
  
Unity recognizes some attributes as [ShaderPropertyFlags](Rendering.ShaderPropertyFlags.md), and does not include those attributes in the return array.  
  
If Unity cannot find a property at the specified index, the function throws an `ArgumentOutOfRangeException`.
