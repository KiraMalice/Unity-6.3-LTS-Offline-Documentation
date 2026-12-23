---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.CapsuleGeometry.Transform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.CapsuleGeometry.Transform.html"
source_sha256: d08efb4ec2f35f4375b69cc23f87be74f81e53f6962d77baa840c520a82a28d6
---

# [CapsuleGeometry](LowLevelPhysics2D.CapsuleGeometry.md).Transform

## Declaration

```csharp
public LowLevelPhysics2D.CapsuleGeometry Transform(LowLevelPhysics2D.PhysicsTransform transform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The geometry to transform with. |

### Returns

**CapsuleGeometry**
The transformed geometry.

### Description

Transform the geometry.

---

## Declaration

```csharp
public LowLevelPhysics2D.CapsuleGeometry Transform(Matrix4x4 transform,
bool scaleRadius);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The transform to be used on the geometry. |
| scaleRadius | Whether to scale the radius of the shape. |

### Returns

**CapsuleGeometry**
The transformed geometry.

### Description

Transform the geometry.
The maximum absolute value component from the scale will be used to scale the [CapsuleGeometry.radius](LowLevelPhysics2D.CapsuleGeometry-radius.md).
