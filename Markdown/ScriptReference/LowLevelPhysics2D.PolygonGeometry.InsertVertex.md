---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PolygonGeometry.InsertVertex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PolygonGeometry.InsertVertex.html"
source_sha256: 9db5b415dd6e6ce9168b3d6355cd07cf369e16caa1d43fa7cfd2738fc4783d36
---

# [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md).InsertVertex

## Declaration

```csharp
public static LowLevelPhysics2D.PolygonGeometry InsertVertex(LowLevelPhysics2D.PolygonGeometry geometry,
int index,
Vector2 vertex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The geometry to adjust. |
| index | The vertex index to insert at. |
| vertex | The vertex to insert. |

### Returns

**PolygonGeometry**
The new geometry with the inserted vertex.

### Description

Insert a vertex into the geometry returning a new geometry with updated normals and centroid.
