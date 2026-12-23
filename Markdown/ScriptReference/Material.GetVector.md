---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.GetVector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.GetVector.html"
source_sha256: 150e2e2b071edf268d45189925b0701bc5a0ee5f1dfde52cf7426ecf7375fb7a
---

# [Material](Material.md).GetVector

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public Vector4 GetVector(string name);
```

## Declaration

```csharp
public Vector4 GetVector(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Get a named vector value.

Four component vectors and colors are the same in Unity shaders. `GetVector` does exactly the same
as [GetColor](Material.GetColor.md) just the input data type is different (`xyzw` in the vector becomes `rgba` in the color).
The only difference is that color values are converted from sRGB to Linear value, when using linear color space
(see [properties in shader programs](../Manual/SL-PropertiesInPrograms.md)).  
  
Additional resources: [GetColor](Material.GetColor.md), [SetVector](Material.SetVector.md), [Shader.PropertyToID](Shader.PropertyToID.md).
