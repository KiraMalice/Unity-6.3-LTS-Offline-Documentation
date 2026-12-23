---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer-sharedMaterials.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer-sharedMaterials.html"
source_sha256: 50bffa7fa90fb34f6cfca896a8dce1be7c5138f56448b94e6f2d8d32532f17dd
---

# [Renderer](Renderer.md).sharedMaterials

## Declaration

```csharp
public Material[] sharedMaterials;
```

### Description

All the shared materials of this object.

This is an array of all materials used by the renderer. Unity supports multiple objects
using a single material; in this case `sharedMaterials` contains all the materials used for this.
[sharedMaterial](Renderer-sharedMaterial.md) and [material](Renderer-material.md) properties return the first used material if
there is more than one.  
  
Modifying any material in `sharedMaterials` will change the appearance of all objects
using this material, and change material settings that are stored in the project too.  
  
It is not recommended to modify materials returned by sharedMaterials.
If you want to modify the material of a renderer use [material](Renderer-material.md) instead.  
  
Note that like all arrays returned by Unity, this returns a copy of materials
array. If you want to change some materials in it, get the value, change an entry and
set materials back.  
  
Additional resources: [material](Renderer-material.md), [sharedMaterial](Renderer-sharedMaterial.md) properties.
