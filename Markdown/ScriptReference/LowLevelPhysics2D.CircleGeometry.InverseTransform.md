---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.CircleGeometry.InverseTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.CircleGeometry.InverseTransform.html"
source_sha256: ce511e83dbfc40607a8a2e0581010b604c9f6953fe3b2cc88e9c6732361fefaf
---

# [CircleGeometry](LowLevelPhysics2D.CircleGeometry.md).InverseTransform

## Declaration

```csharp
public LowLevelPhysics2D.CircleGeometry InverseTransform(LowLevelPhysics2D.PhysicsTransform transform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The geometry to transform with. |

### Returns

**CircleGeometry**
The inverse-transformed geometry.

### Description

Inverse-Transform the geometry.

---

## Declaration

```csharp
public LowLevelPhysics2D.CircleGeometry InverseTransform(Matrix4x4 transform,
bool scaleRadius);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The transform to be used on the geometry. |
| scaleRadius | Whether to scale the radius of the shape. |

### Returns

**CircleGeometry**
The inverse-transformed geometry.

### Description

Inverse-Transform the geometry.
The maximum (minimum in the inverse) absolute value component from the scale will be used to scale the [CircleGeometry.radius](LowLevelPhysics2D.CircleGeometry-radius.md).
