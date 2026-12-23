---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer-materials.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer-materials.html"
source_sha256: e15cc3f954f8ab1f74b3553f495ac9362142ffedb16c096ee0e48afc08f2dab6
---

# [Renderer](Renderer.md).materials

## Declaration

```csharp
public Material[] materials;
```

### Description

Returns all the instantiated materials of this object.

This is an array of all materials used by the renderer. Unity supports a single object
using multiple materials; in this case `materials` contains all the materials.
[sharedMaterial](Renderer-sharedMaterial.md) and [material](Renderer-material.md) properties return the first used material if
there is more than one.  
  
Modifying any material in `materials` will change the appearance of only that object.  
  
Note that like all arrays returned by Unity, this returns a copy of materials
array. If you want to change some materials in it, get the value, change an entry and
set materials back.  
  
**Note:**  
This function automatically instantiates the materials and makes them unique to this renderer.
It is your responsibility to destroy the materials when the game object is being destroyed. [Resources.UnloadUnusedAssets](Resources.UnloadUnusedAssets.md)
also destroys the materials but it is usually only called when loading a new level.
