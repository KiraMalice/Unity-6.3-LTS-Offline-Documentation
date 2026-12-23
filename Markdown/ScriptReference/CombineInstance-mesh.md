---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CombineInstance-mesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CombineInstance-mesh.html"
source_sha256: f06cb2d6df4ed8403a4cdede26d2646a1379c43ecce623aa083eaed26cd1962d
---

# [CombineInstance](CombineInstance.md).mesh

## Declaration

```csharp
public Mesh mesh;
```

### Description

The [Mesh](Mesh.md) to be combined with the other meshes.

The [Mesh.CombineMeshes](Mesh.CombineMeshes.md) method uses this property along with [subMeshIndex](CombineInstance-subMeshIndex.md) to identify the mesh data to copy into the combined mesh.  
  
The default value of this property is `null`.  
  
To combine a mesh, this property must reference a valid, non-null mesh. Furthermore, the mesh must be CPU-readable.
