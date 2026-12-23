---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PolygonGeometry.Transform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PolygonGeometry.Transform.html"
source_sha256: 79bc4cc9c60ee7532dd279c83cf4c245779e9cc23a31bf179fd64a1715d161c7
---

# [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md).Transform

## Declaration

```csharp
public LowLevelPhysics2D.PolygonGeometry Transform(LowLevelPhysics2D.PhysicsTransform transform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The transform used to specify where the geometry is positioned. |

### Returns

**PolygonGeometry**
The transformed geometry.

### Description

Transform the specified geometry.

---

## Declaration

```csharp
public LowLevelPhysics2D.PolygonGeometry Transform(Matrix4x4 transform,
bool scaleRadius);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The transform used to specify where the geometry is positioned. |
| scaleRadius | Whether to scale the radius of the shape. |

### Returns

**PolygonGeometry**
The transformed geometry.

### Description

Transform the specified geometry.
The maximum absolute value component from the scale will be used to scale the [PolygonGeometry.radius](LowLevelPhysics2D.PolygonGeometry-radius.md).
