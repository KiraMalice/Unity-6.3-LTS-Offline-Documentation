---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.BatchForce.ApplyTorque.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.BatchForce.ApplyTorque.html"
source_sha256: 92c62da5a0ba8f9769cafdcfb00c979391b86f3e9626e8804415735364a86982
---

# [PhysicsBody.BatchForce](LowLevelPhysics2D.PhysicsBody.BatchForce.md).ApplyTorque

## Declaration

```csharp
public void ApplyTorque(float torque,
bool wake);
```

### Parameters

| Parameter | Description |
| --- | --- |
| torque | Torque, usually in N\*m. |
| wake | Should the body be woken up. |

### Description

Apply a torque.
This affects the angular velocity without affecting the linear velocity.
[PhysicsBody.ApplyTorque](LowLevelPhysics2D.PhysicsBody.ApplyTorque.md).
