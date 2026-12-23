---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CombineInstance-subMeshIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CombineInstance-subMeshIndex.html"
source_sha256: a8cfe81698924accb50deedb4a3e537e27b2e36bdd98e0f5d81685c67c648cf7
---

# [CombineInstance](CombineInstance.md).subMeshIndex

## Declaration

```csharp
public int subMeshIndex;
```

### Description

The index of the sub-mesh to be combined with the other meshes.

The [Mesh.CombineMeshes](Mesh.CombineMeshes.md) method uses this property along with the [mesh](CombineInstance-mesh.md) property to identify the mesh data copy into the combined mesh. If a mesh contains multiple sub-meshes, you must create a separate `CombineInstance` for each sub-mesh.  
  
The default value of this property is 0.  
  
Accepted values range from greater than or equal to 0 and less than the sub-mesh count for the corresponding [mesh](CombineInstance-mesh.md).
