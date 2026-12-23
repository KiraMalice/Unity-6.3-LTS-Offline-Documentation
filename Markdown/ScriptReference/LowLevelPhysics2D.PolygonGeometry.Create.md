---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PolygonGeometry.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PolygonGeometry.Create.html"
source_sha256: 161b0932a532ba72a57a3bc7e858797ed93ef832dd841672d7e28b77b99bc65c
---

# [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md).Create

## Declaration

```csharp
public static LowLevelPhysics2D.PolygonGeometry Create(ReadOnlySpan<Vector2> vertices,
float radius);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vertices | The vertices to use. |
| radius | The radius to use. |

### Returns

**PolygonGeometry**
The created geometry.

### Description

Create a Polygon from the specified vertices.
The number of vertices must be in the range 3 to [PhysicsConstants.MaxPolygonVertices](LowLevelPhysics2D.PhysicsConstants.MaxPolygonVertices.md).

---

## Declaration

```csharp
public static LowLevelPhysics2D.PolygonGeometry Create(ReadOnlySpan<Vector2> vertices,
float radius,
LowLevelPhysics2D.PhysicsTransform transform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vertices | The vertices to use. |
| radius | The radius to use. |
| transform | The transform used to specify where the geometry is positioned. |

### Returns

**PolygonGeometry**
The created geometry.

### Description

Create a Polygon from the specified vertices.
The number of vertices must be in the range 3 to [PhysicsConstants.MaxPolygonVertices](LowLevelPhysics2D.PhysicsConstants.MaxPolygonVertices.md).

---

## Declaration

```csharp
public static LowLevelPhysics2D.PolygonGeometry Create(ReadOnlySpan<Vector2> vertices,
float radius,
Matrix4x4 transform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vertices | The vertices to use. |
| radius | The radius to use. |
| transform | The transform used to specify where the geometry is positioned. |

### Returns

**PolygonGeometry**
The created geometry.

### Description

Create a Polygon from the specified vertices.
The number of vertices must be in the range 3 to [PhysicsConstants.MaxPolygonVertices](LowLevelPhysics2D.PhysicsConstants.MaxPolygonVertices.md).

---

## Declaration

```csharp
public static LowLevelPhysics2D.PolygonGeometry Create(ref LowLevelPhysics2D.PolygonGeometry.ConvexHull convexHull,
float radius);
```

### Parameters

| Parameter | Description |
| --- | --- |
| convexHull | The convex hull to create the polygon from. |
| radius | The radius to use. |

### Returns

**PolygonGeometry**
The created geometry.

### Description

Create a Polygon from the specified convex hull.
