---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PolygonCollider2D.SetPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PolygonCollider2D.SetPath.html"
source_sha256: c61016a5ef0e814b709a4a02d392bf7e2d161eb1195b103d07ef138a535b0bea
---

# [PolygonCollider2D](PolygonCollider2D.md).SetPath

## Declaration

```csharp
public void SetPath(int index,
Vector2[] points);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | Index of the path to set. |
| points | An ordered array of the vertices (points) that define the path. |

### Description

Define a path by its constituent points.

A *path* is a cyclic sequence of line segments between points that define the outline of the polygon. Because the polygon can have holes and discontinuous parts, its shape is not necessarily defined by a single path. For example, the polygon might actually be 3 separate paths. In this case [SetPath](PolygonCollider2D.SetPath.md) will be called 3 times, with an `index` of 0, 1 and 2. So `index` specifies which of these three collections of points are used.  
  
Additional resources: [pathCount](PolygonCollider2D-pathCount.md), [GetPath](PolygonCollider2D.GetPath.md).

---

## Declaration

```csharp
public void SetPath(int index,
List<Vector2> points);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | Index of the path to set. |
| points | An ordered list of the vertices (points) that define the path. |

### Description

Define a path by its constituent points.

A *path* is a cyclic sequence of line segments between points that define the outline of the polygon. Because the polygon can have holes and discontinuous parts, its shape is not necessarily defined by a single path. For example, the polygon might actually be 3 separate paths. In this case [SetPath](PolygonCollider2D.SetPath.md) will be called 3 times, with an `index` of 0, 1 and 2. So `index` specifies which of these three collections of points are used.  
  
Additional resources: [pathCount](PolygonCollider2D-pathCount.md), [GetPath](PolygonCollider2D.GetPath.md).
