---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MeshTopology.Points.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MeshTopology.Points.html"
source_sha256: 3f867a70a7375b3aee43e271df4e7b6fc75a5c658d0a6df69cb7e6e4f8b36f01
---

# [MeshTopology](MeshTopology.md).Points

## Declaration

```csharp

```

### Description

Interprets indices as individual points without forming connected geometry.

Use the `Points` topology to render the vertices as isolated points within a mesh. This topology is particularly useful for creating point clouds, particle systems, and other similar effects.  
  
To more easily map vertices to indices, set the mesh index buffer to an identity sequence, for example (0, 1, 2, 3, ...).
