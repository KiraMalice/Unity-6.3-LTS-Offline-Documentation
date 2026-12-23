---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.CapsuleGeometry.InverseTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.CapsuleGeometry.InverseTransform.html"
source_sha256: 0bf59c3eb37c05c9b97b9229100041e050a4207c1f63603f3dbc0794ee3661e2
---

# [CapsuleGeometry](LowLevelPhysics2D.CapsuleGeometry.md).InverseTransform

## Declaration

```csharp
public LowLevelPhysics2D.CapsuleGeometry InverseTransform(LowLevelPhysics2D.PhysicsTransform transform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The geometry to transform with. |

### Returns

**CapsuleGeometry**
The inverse-transformed geometry.

### Description

Inverse-Transform the geometry.

---

## Declaration

```csharp
public LowLevelPhysics2D.CapsuleGeometry InverseTransform(Matrix4x4 transform,
bool scaleRadius);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The transform to be used on the geometry. |
| scaleRadius | Whether to scale the radius of the shape. |

### Returns

**CapsuleGeometry**
The inverse-transformed geometry.

### Description

Inverse-Transform the geometry.
The maximum (minimum in the inverse) absolute value component from the scale will be used to scale the [CapsuleGeometry.radius](LowLevelPhysics2D.CapsuleGeometry-radius.md).
