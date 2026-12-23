---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain-preserveTreePrototypeLayers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain-preserveTreePrototypeLayers.html"
source_sha256: 25fc80a78734ed57670de7d4ba4165c6b340a51de45ba133ff368ea1af738ccb
---

# [Terrain](Terrain.md).preserveTreePrototypeLayers

## Declaration

```csharp
public bool preserveTreePrototypeLayers;
```

### Description

Allows you to specify how Unity chooses the [layer](../Manual/Layers.md) for tree instances.

Unity automatically assigns a [layer](../Manual/Layers.md) to the tree instances on your terrain. This property allows you to specify whether the tree instances should have the same layer value as the terrain GameObject, or whether they should take on the same layer value as their tree prototype Prefab (which means each type of tree can have a unique layer value). The default is false, which means trees get the terrain GameObject's layer. Set this value to true if you want your trees to take on the layer value of their prototype Prefabs.
