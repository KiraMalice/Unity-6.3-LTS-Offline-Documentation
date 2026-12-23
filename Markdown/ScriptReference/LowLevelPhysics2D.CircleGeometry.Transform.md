---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.CircleGeometry.Transform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.CircleGeometry.Transform.html"
source_sha256: 474d9d0c3080a0e0de066dee140bbe17d114744928d437b93b7f44525bff1e9a
---

# [CircleGeometry](LowLevelPhysics2D.CircleGeometry.md).Transform

## Declaration

```csharp
public LowLevelPhysics2D.CircleGeometry Transform(LowLevelPhysics2D.PhysicsTransform transform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The geometry to transform with. |

### Returns

**CircleGeometry**
The transformed geometry.

### Description

Transform the geometry.

---

## Declaration

```csharp
public LowLevelPhysics2D.CircleGeometry Transform(Matrix4x4 transform,
bool scaleRadius);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The transform to be used on the geometry. |
| scaleRadius | Whether to scale the radius of the shape. |

### Returns

**CircleGeometry**
The transformed geometry.

### Description

Transform the geometry.
The maximum absolute value component from the scale will be used to scale the [CircleGeometry.radius](LowLevelPhysics2D.CircleGeometry-radius.md).
