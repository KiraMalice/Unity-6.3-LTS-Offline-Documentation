---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CompositeCollider2D.GeometryType.Polygons.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CompositeCollider2D.GeometryType.Polygons.html"
source_sha256: 4ef4e0100e6545b08c28bb956fda3b64b99326ca016d5f7b608da55b30827d4b
---

# [CompositeCollider2D.GeometryType](CompositeCollider2D.GeometryType.md).Polygons

## Declaration

```csharp

```

### Description

Sets the Composite Collider 2D to generate closed outlines for the merged collider geometry consisting of convex polygon shapes.

The polygon geometry is equivalent to using an [PolygonCollider2D](PolygonCollider2D.md) with the polygon outlines from other colliders being merged then decomposed into multiple convex polygon shapes forming a closed outline composite. The interior of this closed outline registers collisions or triggers.  
  
This is usually the least efficient geometry to use as it produces multiple shapes or edges. These multiple shapes cause unwanted collisions when two separate colliders come in contact with each other even when they are aligned perfectly. Only use this geometry type when you need to detect the interior of the composite outline, such as when you use triggers.  
  
Any interior holes caused by forming the Composite Collider 2D does not register any collision or trigger.
