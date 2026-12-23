---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.ApplyAngularImpulse.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.ApplyAngularImpulse.html"
source_sha256: 6b1771d43163c2e348f3b472e6dc9e1696b135815fd0b1b23bcde263d46aee14
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).ApplyAngularImpulse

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
