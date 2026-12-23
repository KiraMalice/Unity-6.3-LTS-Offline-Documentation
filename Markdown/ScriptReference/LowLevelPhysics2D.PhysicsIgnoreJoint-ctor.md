---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsIgnoreJoint-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsIgnoreJoint-ctor.html"
source_sha256: 5007252fa47473450705d5dea7e603fff45dfbb12c364864e849ce7d33198cfd
---

# PhysicsIgnoreJoint Constructor

## Declaration

```csharp
public PhysicsIgnoreJoint(LowLevelPhysics2D.PhysicsJoint physicsJoint);
```

### Parameters

| Parameter | Description |
| --- | --- |
| physicsJoint | The base joint to cast. |

### Description

Create a [PhysicsIgnoreJoint](LowLevelPhysics2D.PhysicsIgnoreJoint.md) from the specified base joint.
The provided joint must be a joint type of [PhysicsJoint.JointType.IgnoreJoint](LowLevelPhysics2D.PhysicsJoint.JointType.IgnoreJoint.md).
