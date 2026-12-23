---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.GetTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.GetTexture.html"
source_sha256: 355c547796cab8f3a4d9dc1bf2b67a1fa2a78bf81887b7c0890e5f3fa921d999
---

# [Material](Material.md).GetTexture

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public Texture GetTexture(string name);
```

## Declaration

```csharp
public Texture GetTexture(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Get a named texture.

Many shaders use more than one texture. Use GetTexture to get the `propertyName` texture.  
  
 If the texture is not found, the method writes an error message to the console and returns `null`.  
  
Common texture names used by Unity's builtin shaders:   
`"_MainTex"` is the main diffuse texture. This can also be accessed via [mainTexture](Material-mainTexture.md) property.   
`"_BumpMap"` is the normal map.   
`"_Cube"` is the reflection cubemap.  
  
Additional resources: [mainTexture](Material-mainTexture.md) property, [SetTexture](Material.SetTexture.md), [Shader.PropertyToID](Shader.PropertyToID.md).
