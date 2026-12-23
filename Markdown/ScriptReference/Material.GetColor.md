---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.GetColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.GetColor.html"
source_sha256: 4c8a73a0bbbe371bf03575e10efa8958a2683f518a6d17c562d112936168746c
---

# [Material](Material.md).GetColor

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public Color GetColor(string name);
```

## Declaration

```csharp
public Color GetColor(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Get a named color value.

Many shaders use more than one color. Use GetColor to get the `propertyName` color.  
  
Common color names used by Unity's builtin shaders:   
`"_Color"` is the main color of a material. This can also be accessed via [color](Material-color.md) property.   
`"_SpecColor"` is the specular color of a material (used in specular/glossy/vertexlit shaders).   
`"_EmissionColor"` is the emissive color of a material (used in vertexlit shaders).   
`"_ReflectColor"` is the reflection color of the material (used in reflective shaders).  
  
Additional resources: [color](Material-color.md) property, [SetColor](Material.SetColor.md), [Shader.PropertyToID](Shader.PropertyToID.md).
