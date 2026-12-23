---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Projector-material.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Projector-material.html"
source_sha256: 93a169d8c56cd0e71ddaa869e0f7de92c473e532cd3788664ee92cd0c6c18c45
---

# [Projector](Projector.md).material

[Switch to Manual](../Manual/class-Projector.md "Go to Projector Component in the Manual")

## Declaration

```csharp
public Material material;
```

### Description

The material that will be projected onto every object.

Note that unlike [Renderer.material](Renderer-material.md), this returns a shared material reference and not a unique duplicate.  
  
Projector does nothing if it has no material set up.
The [Standard Assets](https://assetstore.unity.com/packages/essentials/asset-packs/standard-assets-32351)  package
contains an example of Projector's material in *Blob-Shadow* folder.  
  
Additional resources: [projector component](../Manual/class-Projector.md), [Material](Material.md) class.
