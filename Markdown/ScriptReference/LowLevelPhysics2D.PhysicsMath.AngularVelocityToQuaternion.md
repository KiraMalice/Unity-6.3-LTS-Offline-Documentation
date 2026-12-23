---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsMath.AngularVelocityToQuaternion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsMath.AngularVelocityToQuaternion.html"
source_sha256: 03f0c40182312d9955cd3f138d6adadd3394b520546fa9176dde306cbcfde43d
---

# [PhysicsMath](LowLevelPhysics2D.PhysicsMath.md).AngularVelocityToQuaternion

## Declaration

```csharp
public static Quaternion AngularVelocityToQuaternion(float angularVelocity,
float deltaTime,
LowLevelPhysics2D.PhysicsWorld.TransformPlane transformPlane);
```

### Parameters

| Parameter | Description |
| --- | --- |
| angularVelocity | The 2D angular velocity, in radians. |
| deltaTime | The time over which to apply the angular velocity, in seconds. |
| transformPlane | The transform plane to use. |

### Returns

**Quaternion**
The transformed rotation.

### Description

Calculate a UnityEngine.Quaternion given a 2D angular velocity and a time to integrate over using the selected transform plane.
