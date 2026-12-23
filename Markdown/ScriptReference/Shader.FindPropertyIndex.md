---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.FindPropertyIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.FindPropertyIndex.html"
source_sha256: f0498018b25eae8d309d6d28fc4bb7eb40d73fe51f8bdcc2378d45b9321dd906
---

# [Shader](Shader.md).FindPropertyIndex

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public int FindPropertyIndex(string propertyName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propertyName | The name of the shader property. |

### Description

Finds the index of a shader property by its name.

You can use the index with functions such as [GetPropertyType](Shader.GetPropertyType.md) and [GetPropertyFlags](Shader.GetPropertyFlags.md) to get more detailed property information. If Unity cannot find a property with the given name, the function returns -1.
