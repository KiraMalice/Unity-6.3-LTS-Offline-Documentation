---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PolygonGeometry.InverseTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PolygonGeometry.InverseTransform.html"
source_sha256: 33dd463788099a7986637895732d17ddcb5f5177018ef5585a2185df937df73c
---

# [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md).InverseTransform

## Declaration

```csharp
public LowLevelPhysics2D.PolygonGeometry InverseTransform(LowLevelPhysics2D.PhysicsTransform transform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The geometry to transform with. |

### Returns

**PolygonGeometry**
The inverse-transformed geometry.

### Description

Inverse-Transform the geometry.

---

## Declaration

```csharp
public LowLevelPhysics2D.PolygonGeometry InverseTransform(Matrix4x4 transform,
bool scaleRadius);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The transform to be used on the geometry. |
| scaleRadius | Whether to scale the radius of the shape. |

### Returns

**PolygonGeometry**
The inverse-transformed geometry.

### Description

Inverse-Transform the geometry.
The maximum (minimum in the inverse) absolute value component from the scale will be used to scale the [PolygonGeometry.radius](LowLevelPhysics2D.PolygonGeometry-radius.md).
