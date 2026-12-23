---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.GetGlobalColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.GetGlobalColor.html"
source_sha256: 81ddf4da7e1e8befd6087d14d0b63bb7e7c6f1dada2ac5a2046d22fb050b2886
---

# [Shader](Shader.md).GetGlobalColor

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static Color GetGlobalColor(string name);
```

## Declaration

```csharp
public static Color GetGlobalColor(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Gets a global color property for all shaders previously set using [SetGlobalColor](Shader.SetGlobalColor.md).

It is only an alias to [GetGlobalVector](Shader.GetGlobalVector.md) that the vector value is cast to color. No sRGB-linear conversion is done during the function call.  
  
Additional resources: [GetGlobalVector](Shader.GetGlobalVector.md).
