---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsRotate.LerpRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsRotate.LerpRotation.html"
source_sha256: fe30117901aca211f0eb890b5bc788d09ddd9d5cb7684b32d0431a4d3cd7f23f
---

# [PhysicsRotate](LowLevelPhysics2D.PhysicsRotate.md).LerpRotation

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsRotate LerpRotation(LowLevelPhysics2D.PhysicsRotate rotation,
float interval);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rotation | The rotation to lerp with against the current rotation. |
| interval | The lerp interval, typically in the range [0, 1]. A value outside of this range performs normalized linear extrapolation. |

### Returns

**PhysicsRotate**
The normalized linear interpolation/extrapolation.

### Description

Calculate the normalized linear interpolation of this rotation and the specified rotation using the specified interval.

---

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsRotate LerpRotation(LowLevelPhysics2D.PhysicsRotate rotationA,
LowLevelPhysics2D.PhysicsRotate rotationB,
float interval);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rotationA | The rotation to lerp from. |
| rotationB | The rotation to lerp to. |
| interval | The lerp interval, typically in the range [0, 1]. A value outside of this range performs normalized linear extrapolation. |

### Returns

**PhysicsRotate**
The normalized linear interpolation/extrapolation.

### Description

Calculate the normalized linear interpolation between two rotations using the specified fraction.
