---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.GetTextureOffset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.GetTextureOffset.html"
source_sha256: b696d5f91018e9028e2e16fbf679c32bdfcad323a91c82af8f2e061c0881c049
---

# [Material](Material.md).GetTextureOffset

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public Vector2 GetTextureOffset(string name);
```

## Declaration

```csharp
public Vector2 GetTextureOffset(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Gets the placement offset of texture `propertyName`.

Common texture names used by Unity's builtin shaders:   
`"_MainTex"` is the main diffuse texture. This can also be accessed via [mainTextureOffset](Material-mainTextureOffset.md) property.   
`"_BumpMap"` is the normal map.   
`"_Cube"` is the reflection cubemap.  
  
Additional resources: [mainTextureOffset](Material-mainTextureOffset.md) property, [SetTextureOffset](Material.SetTextureOffset.md).
