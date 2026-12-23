---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PolygonGeometry.DeleteVertex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PolygonGeometry.DeleteVertex.html"
source_sha256: 460181896aba8ff15e4cf80580da63956b47ff2a989b25b3b23fe18943ec09a1
---

# [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md).DeleteVertex

## Declaration

```csharp
public static LowLevelPhysics2D.PolygonGeometry DeleteVertex(LowLevelPhysics2D.PolygonGeometry geometry,
int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The geometry to adjust. |
| index | The vertex index to delete. |

### Returns

**PolygonGeometry**
The new geometry with the deleted vertex.

### Description

Delete a vertex from the geometry returning a new geometry with updated normals and centroid.
