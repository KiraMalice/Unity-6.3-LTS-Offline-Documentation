---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.GetTextureScale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.GetTextureScale.html"
source_sha256: d495f1fedb55c7085f3b84582d7e3f78cd04c6b96579b7c68b3bae9f4f6d6a46
---

# [Material](Material.md).GetTextureScale

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public Vector2 GetTextureScale(string name);
```

## Declaration

```csharp
public Vector2 GetTextureScale(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Gets the placement scale of texture `propertyName`.

Common texture names used by Unity's builtin shaders:   
`"_MainTex"` is the main diffuse texture. This can also be accessed via [mainTextureScale](Material-mainTextureScale.md) property.   
`"_BumpMap"` is the normal map.   
`"_Cube"` is the reflection cubemap.  
  
Additional resources: [mainTextureScale](Material-mainTextureScale.md) property, [SetTextureScale](Material.SetTextureScale.md).
