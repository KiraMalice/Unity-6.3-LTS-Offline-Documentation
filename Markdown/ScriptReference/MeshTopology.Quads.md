---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MeshTopology.Quads.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MeshTopology.Quads.html"
source_sha256: 13be1a1cb2c616ba7fe0a4829a2096ed20874e791487a2a3ec3ae9f949ad9f8a
---

# [MeshTopology](MeshTopology.md).Quads

## Declaration

```csharp

```

### Description

Connects indices in groups of four to form quadrilateral faces.

Use the `Quads` topology to construct meshes made of four-sided polygons, where each quad connects four vertices to create a rectangular shape.  
  
Unity often emulates quad topology, which means it converts quad meshes to triangle topology during processing. For better performance and simplicity, use triangle topology directly. Use quads only when you need to, for example if you work with tessellation shaders that operate on quad patches.
