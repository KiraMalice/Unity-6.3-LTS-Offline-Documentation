---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.Bounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.Bounds.html"
source_sha256: b521a5b977b4c8ee62113802d7b40af09d3fb2930760b3b04502d2ce2ca649ba
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).Bounds

## Declaration

```csharp
public static Rect Bounds(BezierPathSegment[] path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The path to compute the bounds from |

### Returns

**Rect**
A Rect containing the axis-aligned bounding-box of the contour

### Description

Computes the bounds of a bezier path.

---

## Declaration

```csharp
public static Rect Bounds(IEnumerable<Vector2> vertices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vertices | The list of vertices to compute the bounds from |

### Returns

**Rect**
A Rect containing the axis-aligned bounding-box of the vertices

### Description

Computes the bounds of a list of vertices.

---

## Declaration

```csharp
public static void Bounds(Unity.VectorGraphics.BezierSegment segment,
out Vector2 min,
out Vector2 max);
```

### Parameters

| Parameter | Description |
| --- | --- |
| segment | The segment to flip |
| min | The output min value of the segment |
| max | The output max value of the segment |

### Description

Computes the bounds of a segment.
