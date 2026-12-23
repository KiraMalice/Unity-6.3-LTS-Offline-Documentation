---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.GetPropertyRangeLimits.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.GetPropertyRangeLimits.html"
source_sha256: c04513ac5b49746620efea7e193637c9b95307e7036ceb8837b8b76c9d4b8bb2
---

# [Shader](Shader.md).GetPropertyRangeLimits

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public Vector2 GetPropertyRangeLimits(int propertyIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propertyIndex | The index of the shader property. |

### Description

Returns the min and max limits for a [Range](Rendering.ShaderPropertyType.Range.md) property at the specified index.

If Unity cannot find a property at the specified index, the function throws an `ArgumentOutOfRangeException`.
If the property type is not Range, the function throws an `ArgumentException`.
