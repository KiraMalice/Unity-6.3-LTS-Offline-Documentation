---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.BatchImpulse.ApplyAngularImpulse.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.BatchImpulse.ApplyAngularImpulse.html"
source_sha256: aba51cf5747577c0fc3dfe88ab4412ba12dade3ebf9deaad17276310ef7e3d8d
---

# [PhysicsBody.BatchImpulse](LowLevelPhysics2D.PhysicsBody.BatchImpulse.md).ApplyAngularImpulse

## Declaration

```csharp
public void ApplyAngularImpulse(float impulse,
bool wake);
```

### Parameters

| Parameter | Description |
| --- | --- |
| impulse | The angular impulse, usually in units of kg"m"m/s. |
| wake | Should the body be woken up. |

### Description

Apply an angular impulse.
This should be used for one-shot impulses.
If you need a steady torque, use a torque instead, which will work better with the sub-stepping solver.
[PhysicsBody.ApplyAngularImpulse](LowLevelPhysics2D.PhysicsBody.ApplyAngularImpulse.md).
