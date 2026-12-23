---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.ApplyTorque.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.ApplyTorque.html"
source_sha256: e672e49accde49654d3991ae54f7f3e1e7f184bcdebc9cd3e1c764021ff42580
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).ApplyTorque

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
