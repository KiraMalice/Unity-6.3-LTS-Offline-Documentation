---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CompositeCollider2D.GetPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CompositeCollider2D.GetPath.html"
source_sha256: d607bc51a802d90fde1604ccec81646461490de30488bafa0f9ce95e47c16f99
---

# [CompositeCollider2D](CompositeCollider2D.md).GetPath

## Declaration

```csharp
public int GetPath(int index,
Vector2[] points);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the path from 0 to [pathCount](CompositeCollider2D-pathCount.md) minus 1. |
| points | An ordered array of the vertices (points) in the selected path. |

### Returns

**int**
Returns the number of points placed in the `points` array.

### Description

Gets a path from the Collider by its index.

A *path* is a cyclic sequence of line segments between points that define the outline of the Collider. Since the Collider can have holes and discontinuous parts, its shape is not necessarily defined by a single path.  
  
Returns the number of points placed in the `points` array.  
  
Additional resources: [GetPathPointCount](CompositeCollider2D.GetPathPointCount.md) & [pathCount](CompositeCollider2D-pathCount.md).

---

## Declaration

```csharp
public int GetPath(int index,
List<Vector2> points);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the path from 0 to [pathCount](CompositeCollider2D-pathCount.md) minus 1. |
| points | An ordered list of the vertices (points) in the selected path. |

### Returns

**int**
Returns the number of points placed in the `points` list.

### Description

Gets a path from the Collider by its index.

A *path* is a cyclic sequence of line segments between points that define the outline of the Collider. Since the Collider can have holes and discontinuous parts, its shape is not necessarily defined by a single path.  
  
The integer return value is the number of results written into the `results` list. The results list will be resized if it doesn't contain enough elements to report all the results. This prevents memory from being allocated for results when the `results` list does not need to be resized, and improves garbage collection performance when the query is performed frequently.  
  
Additional resources: [GetPathPointCount](CompositeCollider2D.GetPathPointCount.md) & [pathCount](CompositeCollider2D-pathCount.md).
