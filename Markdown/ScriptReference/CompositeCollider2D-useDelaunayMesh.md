---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CompositeCollider2D-useDelaunayMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CompositeCollider2D-useDelaunayMesh.html"
source_sha256: b0b531ac4f089000eb4389ecb8607a07945da42d73b14a931f0e9f5fd8f25d97
---

# [CompositeCollider2D](CompositeCollider2D.md).useDelaunayMesh

## Declaration

```csharp
public bool useDelaunayMesh;
```

### Description

When the value is true, the Collider uses an additional Delaunay triangulation step to produce the Collider mesh. When the value is false, this additional step does not occur.

Using Delaunay triangulation can reduce the number of shapes created in the Collider mesh and reduce the number of small triangle fans produced, both of which can improve overall physics performance.
