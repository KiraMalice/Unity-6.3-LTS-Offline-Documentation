---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MeshRenderer-subMeshStartIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MeshRenderer-subMeshStartIndex.html"
source_sha256: c89aaedf16ba46498a2c84dfde0c5f4b2426cf919715f8b9025ba98b7c1645bc
---

# [MeshRenderer](MeshRenderer.md).subMeshStartIndex

[Switch to Manual](../Manual/class-MeshRenderer.md "Go to MeshRenderer Component in the Manual")

## Declaration

```csharp
public int subMeshStartIndex;
```

### Description

Index of the first sub-mesh to use from the [Mesh](Mesh.md) associated with this MeshRenderer (Read Only).

This value is 0 except when using [Mesh.CombineMeshes](Mesh.CombineMeshes.md) or static batching.
