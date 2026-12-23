---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsFixedJoint-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsFixedJoint-ctor.html"
source_sha256: 71afcf41868ddca05f9660c08f48bcfc45652d0cbcc2a8e40f4973828db12a72
---

# PhysicsFixedJoint Constructor

## Declaration

```csharp
public PhysicsFixedJoint(LowLevelPhysics2D.PhysicsJoint physicsJoint);
```

### Parameters

| Parameter | Description |
| --- | --- |
| physicsJoint | The base joint to cast. |

### Description

Create a [PhysicsFixedJoint](LowLevelPhysics2D.PhysicsFixedJoint.md) from the specified base joint.
The provided joint must be a joint type of [PhysicsJoint.JointType.FixedJoint](LowLevelPhysics2D.PhysicsJoint.JointType.FixedJoint.md).
