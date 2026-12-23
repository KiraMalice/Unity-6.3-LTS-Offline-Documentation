---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MeshTopology.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MeshTopology.html"
source_sha256: 57188f58ade980dc0c4a113de6adc2c70d2af3663421cf036992dcb7178a6b53
---

# MeshTopology

enumeration

## Declaration

```csharp

```

### Description

Specifies how the indices in a mesh's index buffer are used to construct geometry.

Depending on the topology type, the combination of indices and vertices form shapes such as triangles, quads, lines, or points.   
  
The most commonly used topology is [MeshTopology.Triangles](MeshTopology.Triangles.md), as most hardware is optimized to render triangles efficiently. In meshes with multiple sub-meshes, the topology can be individually set for each sub-mesh.  
  
This enum is commonly used in scripts to define geometry or create procedural meshes.

```csharp
// This example demonstrates how to create a mesh with two sub-meshes, each using a distinct topology.
Mesh mesh = new Mesh();
mesh.vertices = new Vector3[]
{
    new Vector3(0, 0, 0),
    new Vector3(1, 0, 0),
    new Vector3(0, 1, 0),
    new Vector3(1, 1, 0),
};
mesh.subMeshCount = 2;
mesh.SetIndices(new int[] { 0, 2, 1 }, MeshTopology.Triangles, 1);
mesh.SetIndices(new int[] { 0, 2, 3, 1, 0 }, MeshTopology.LineStrip, 0);
mesh.RecalculateNormals();
```

Additional resources: [Mesh](Mesh.md), [SubMeshDescriptor](Rendering.SubMeshDescriptor.md), [Mesh.SetIndices](Mesh.SetIndices.md).

### Properties

| Property | Description |
| --- | --- |
| [Triangles](MeshTopology.Triangles.md) | Connects indices in groups of three to form triangular faces. |
| [Quads](MeshTopology.Quads.md) | Connects indices in groups of four to form quadrilateral faces. |
| [Lines](MeshTopology.Lines.md) | Connects pairs of indices to form individual line segments. |
| [LineStrip](MeshTopology.LineStrip.md) | Connects indices consecutively to form a single continuous line. |
| [Points](MeshTopology.Points.md) | Interprets indices as individual points without forming connected geometry. |
