---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer-sharedMaterial.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer-sharedMaterial.html"
source_sha256: e9d26346ee3fee518cab3fb99cc048f11be63140ec3a0dedb4b1156303bc1ead
---

# [Renderer](Renderer.md).sharedMaterial

## Declaration

```csharp
public Material sharedMaterial;
```

### Description

The shared material of this object.

Modifying `sharedMaterial` will change the appearance of all objects using this material,
and change material settings that are stored in the project too.  
  
It is not recommended to modify materials returned by sharedMaterial.
If you want to modify the material of a renderer use [material](Renderer-material.md) instead.  
  
Additional resources: [material](Renderer-material.md) property.
