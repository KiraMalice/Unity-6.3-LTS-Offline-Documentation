---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.ChainSegmentGeometry.InverseTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.ChainSegmentGeometry.InverseTransform.html"
source_sha256: ce6400fec072d7579d50cb7f5fbe4e26c1e20734ff8f92e989e2c0b402c61ede
---

# [ChainSegmentGeometry](LowLevelPhysics2D.ChainSegmentGeometry.md).InverseTransform

## Declaration

```csharp
public LowLevelPhysics2D.ChainSegmentGeometry InverseTransform(LowLevelPhysics2D.PhysicsTransform transform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The geometry to transform with. |

### Returns

**ChainSegmentGeometry**
The inverse-transformed geometry.

### Description

Inverse-Transform the geometry.

---

## Declaration

```csharp
public LowLevelPhysics2D.ChainSegmentGeometry InverseTransform(Matrix4x4 transform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The transform to be used on the geometry. |

### Returns

**ChainSegmentGeometry**
The inverse-transformed geometry.

### Description

Inverse-Transform the geometry.
