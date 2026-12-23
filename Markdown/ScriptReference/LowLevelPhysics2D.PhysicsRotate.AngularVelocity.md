---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsRotate.AngularVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsRotate.AngularVelocity.html"
source_sha256: d97eedcc99963a3a18b8795c2cecc12f9b3f742cf1b8c6798dce0302e4abf46a
---

# [PhysicsRotate](LowLevelPhysics2D.PhysicsRotate.md).AngularVelocity

## Declaration

```csharp
public float AngularVelocity(LowLevelPhysics2D.PhysicsRotate rotation,
float deltaTime);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rotation | The rotation used as a calculation to rotate to. |
| deltaTime | The delta time over which the rotation would take place, in seconds. |

### Returns

**float**
The angular velocity required to rotate to the specified rotation, in radians per second.

### Description

Calculate the angular velocity necessary to rotate the current rotation and the specified rotation over a given time.

---

## Declaration

```csharp
public static float AngularVelocity(LowLevelPhysics2D.PhysicsRotate rotationA,
LowLevelPhysics2D.PhysicsRotate rotationB,
float deltaTime);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rotationA | The rotation to rotate from. |
| rotationB | The rotation to rotate to. |
| deltaTime | The delta time over which the rotation would take place, in seconds. |

### Returns

**float**
The angular velocity required to rotate between the specified rotations, in radians per second.

### Description

Calculate the angular velocity necessary to rotate between two rotations over a given time.
