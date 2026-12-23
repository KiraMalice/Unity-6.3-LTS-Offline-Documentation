---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsShapeType2D.Edges.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsShapeType2D.Edges.html"
source_sha256: 7b6d3bb7f42cd00bcdc62a82d301803c10173f04c18440e83bc8fbe6c0afe393
---

# [PhysicsShapeType2D](PhysicsShapeType2D.md).Edges

## Declaration

```csharp

```

### Description

Use multiple edges to interpret the [PhysicsShape2D](PhysicsShape2D.md) geometry.

An edge geometry type is comprised of an unlimited quantity of vertices in the [PhysicsShape2D](PhysicsShape2D.md) and a [PhysicsShape2D.radius](PhysicsShape2D-radius.md). The vertices represent the consecutive edges where each vertex connects to the next vertex. These edges represent an open shape with no interior even if the first and last vertices overlap. The [PhysicsShape2D.radius](PhysicsShape2D-radius.md) is the radius of all edges. (Edges with a radius of zero become infinitely thin edges while a radius greater than zero results in capsule shaped edges i.e. any edge with a radius.)  
  
Edges also have an [PhysicsShape2D.adjacentStart](PhysicsShape2D-adjacentStart.md) and [PhysicsShape2D.adjacentEnd](PhysicsShape2D-adjacentEnd.md) feature allowing separate edge shapes to be joined.  
  
**NOTE**: You should ensure that edges do not self-intersect as this can produce incorrect collision responses. As checking self-intersection has a runtime cost, this constraint is not validated and so you should ensure this does not occur.
