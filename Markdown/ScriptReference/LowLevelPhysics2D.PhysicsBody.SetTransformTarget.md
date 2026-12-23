---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.SetTransformTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.SetTransformTarget.html"
source_sha256: db5a5c5ad7a918998314849374f7455e2c5bc9f641635abcd9b4e263ff173cfc
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).SetTransformTarget

## Declaration

```csharp
public void SetTransformTarget(LowLevelPhysics2D.PhysicsTransform transform,
float deltaTime);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The transform target for the body. |
| deltaTime | The timer over which to calculate the required velocities to move to the transform. |

### Description

Set the [PhysicsBody.linearVelocity](LowLevelPhysics2D.PhysicsBody-linearVelocity.md) and [PhysicsBody.angularVelocity](LowLevelPhysics2D.PhysicsBody-angularVelocity.md) to reach the specified transform in the specified time.
The resultant transform will be closed by may not be exact.
This is designed ideally for Kinematic bodies but will work with Dynamic bodies if nothing changes the assigned velocities.
This will be ignored if the calculated [PhysicsBody.linearVelocity](LowLevelPhysics2D.PhysicsBody-linearVelocity.md) and [PhysicsBody.angularVelocity](LowLevelPhysics2D.PhysicsBody-angularVelocity.md) would be below the [PhysicsBody.sleepThreshold](LowLevelPhysics2D.PhysicsBody-sleepThreshold.md).
This will automatically wake the body if it is asleep.
