---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.SegmentGeometry.InverseTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.SegmentGeometry.InverseTransform.html"
source_sha256: 2bc15b3ce7ffabf7327015383941d9cbf3be54920676194df9120c26d2e974c4
---

# [SegmentGeometry](LowLevelPhysics2D.SegmentGeometry.md).InverseTransform

## Declaration

```csharp
public LowLevelPhysics2D.SegmentGeometry InverseTransform(LowLevelPhysics2D.PhysicsTransform transform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The geometry to transform with. |

### Returns

**SegmentGeometry**
The inverse-transformed geometry.

### Description

Inverse-Transform the geometry.

---

## Declaration

```csharp
public LowLevelPhysics2D.SegmentGeometry InverseTransform(Matrix4x4 transform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The transform to be used on the geometry. |

### Returns

**SegmentGeometry**
The inverse-transformed geometry.

### Description

Inverse-Transform the geometry.
