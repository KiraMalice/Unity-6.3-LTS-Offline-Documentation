---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.TilemapCollider2D-useDelaunayMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.TilemapCollider2D-useDelaunayMesh.html"
source_sha256: 0226d4e664f8188719d490f485712886de5c466734f43bcd2dcef20f48d535b6
---

# [TilemapCollider2D](Tilemaps.TilemapCollider2D.md).useDelaunayMesh

## Declaration

```csharp
public bool useDelaunayMesh;
```

### Description

When the value is true, the Collider uses an additional Delaunay triangulation step to produce the Collider mesh. When the value is false, this additional step does not occur.

Using Delaunay triangulation can reduce the number of shapes created in the Collider mesh and reduce the number of small triangle fans produced, both of which can improve overall physics performance.
