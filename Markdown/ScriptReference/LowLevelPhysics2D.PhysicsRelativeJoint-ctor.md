---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsRelativeJoint-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsRelativeJoint-ctor.html"
source_sha256: 3a847082858835965b68912b0083f721a65ada75907ab0cd1cca0d505d3d22de
---

# PhysicsRelativeJoint Constructor

## Declaration

```csharp
public PhysicsRelativeJoint(LowLevelPhysics2D.PhysicsJoint physicsJoint);
```

### Parameters

| Parameter | Description |
| --- | --- |
| physicsJoint | The base joint to cast. |

### Description

Create a [PhysicsRelativeJoint](LowLevelPhysics2D.PhysicsRelativeJoint.md) from the specified base joint.
The provided joint must be a joint type of [PhysicsJoint.JointType.RelativeJoint](LowLevelPhysics2D.PhysicsJoint.JointType.RelativeJoint.md).
