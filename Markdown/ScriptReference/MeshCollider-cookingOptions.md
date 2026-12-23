---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MeshCollider-cookingOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MeshCollider-cookingOptions.html"
source_sha256: 5d441fe43df622890f951289393d1da5835b3c9dc97bfed8de2a184c86ee16ac
---

# [MeshCollider](MeshCollider.md).cookingOptions

[Switch to Manual](../Manual/class-MeshCollider.md "Go to MeshCollider Component in the Manual")

## Declaration

```csharp
public MeshColliderCookingOptions cookingOptions;
```

### Description

Options used to enable or disable certain features in mesh cooking.

Mesh cooking is a process of turning a normal mesh into a mesh that is suitable for use in the physics engine. Cooking builds the spatial search structures for the physics queries such as [Physics.Raycast](Physics.Raycast.md) as well as supporting structures for the contacts generation. Any mesh has to be cooked before using it runtime. This can happen at import time (if you set the "Generate Colliders" option of the ModelImporter) or run-time.  
  
Mostly useful when generating meshes run-time as it allows to disable certain validity checks that take time to run. Note that with the validity checks disabled, it's the user's responsibilty to provide valid data, otherwise the behaviour might be undefined.
