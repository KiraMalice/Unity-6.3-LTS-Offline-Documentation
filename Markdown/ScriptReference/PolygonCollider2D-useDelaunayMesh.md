---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PolygonCollider2D-useDelaunayMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PolygonCollider2D-useDelaunayMesh.html"
source_sha256: 7c1d15e86f8b4145b826282efad94497841c0856bd521e2aea5ce6137225ed59
---

# [PolygonCollider2D](PolygonCollider2D.md).useDelaunayMesh

## Declaration

```csharp
public bool useDelaunayMesh;
```

### Description

When the value is true, the Collider uses an additional Delaunay triangulation step to produce the Collider mesh. When the value is false, this additional step does not occur.

Using Delaunay triangulation can reduce the number of shapes created in the Collider mesh and reduce the number of small triangle fans produced, both of which can improve overall physics performance.
