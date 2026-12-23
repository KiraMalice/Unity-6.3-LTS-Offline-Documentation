---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.TestOverlapGeometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.TestOverlapGeometry.html"
source_sha256: 7b1524603a21c70d6b29b842a96cdf0af5dd12e2101c6bae94d6dd2edcc3b62c
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).TestOverlapGeometry

## Declaration

```csharp
public bool TestOverlapGeometry(LowLevelPhysics2D.CircleGeometry geometry,
LowLevelPhysics2D.PhysicsQuery.QueryFilter filter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The Circle geometry used to check overlap. This must be in world-space. |
| filter | The filter to control the result returned. |

### Returns

**bool**
If the query overlaps anything.

### Description

Tests if the provided Circle geometry overlaps any shapes.
A circle with a radius of zero is equivalent to [PhysicsWorld.TestOverlapPoint](LowLevelPhysics2D.PhysicsWorld.TestOverlapPoint.md).
See [CircleGeometry](LowLevelPhysics2D.CircleGeometry.md) and [QueryFilter](LowLevelPhysics2D.PhysicsQuery.QueryFilter.md).

---

## Declaration

```csharp
public bool TestOverlapGeometry(LowLevelPhysics2D.CapsuleGeometry geometry,
LowLevelPhysics2D.PhysicsQuery.QueryFilter filter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The Capsule geometry used to check overlap. This must be in world-space. |
| filter | The filter to control the result returned. |

### Returns

**bool**
If the query overlaps anything.

### Description

Tests if the provided Capsule geometry overlaps any shapes.
See [CapsuleGeometry](LowLevelPhysics2D.CapsuleGeometry.md) and [QueryFilter](LowLevelPhysics2D.PhysicsQuery.QueryFilter.md).

---

## Declaration

```csharp
public bool TestOverlapGeometry(LowLevelPhysics2D.PolygonGeometry geometry,
LowLevelPhysics2D.PhysicsQuery.QueryFilter filter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The Polygon geometry used to check overlap. This must be in world-space. |
| filter | The filter to control the result returned. |

### Returns

**bool**
If the query overlaps anything.

### Description

Tests if the provided Polygon geometry overlaps any shapes.
See [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md) and [QueryFilter](LowLevelPhysics2D.PhysicsQuery.QueryFilter.md).

---

## Declaration

```csharp
public bool TestOverlapGeometry(LowLevelPhysics2D.SegmentGeometry geometry,
LowLevelPhysics2D.PhysicsQuery.QueryFilter filter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The Segment geometry used to check overlap. This must be in world-space. |
| filter | The filter to control the result returned. |

### Returns

**bool**
If the query overlaps anything.

### Description

Tests if the provided Segment geometry overlaps any shapes.
See [SegmentGeometry](LowLevelPhysics2D.SegmentGeometry.md) and [QueryFilter](LowLevelPhysics2D.PhysicsQuery.QueryFilter.md).

---

## Declaration

```csharp
public bool TestOverlapGeometry(LowLevelPhysics2D.ChainSegmentGeometry geometry,
LowLevelPhysics2D.PhysicsQuery.QueryFilter filter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The Chain-Segment geometry used to check overlap. This must be in world-space. |
| filter | The filter to control the result returned. |

### Returns

**bool**
If the query overlaps anything.

### Description

Tests if the provided Chain-Segment geometry overlaps any shapes.
See [ChainSegmentGeometry](LowLevelPhysics2D.ChainSegmentGeometry.md) and [QueryFilter](LowLevelPhysics2D.PhysicsQuery.QueryFilter.md).
