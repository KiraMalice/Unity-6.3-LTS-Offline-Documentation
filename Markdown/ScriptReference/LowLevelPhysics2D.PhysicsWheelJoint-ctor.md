---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWheelJoint-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWheelJoint-ctor.html"
source_sha256: 9a5e9ac6d615d34e2ab3568eaa733a864925c30320c9c0554e9056bddf0383d9
---

# PhysicsWheelJoint Constructor

## Declaration

```csharp
public PhysicsWheelJoint(LowLevelPhysics2D.PhysicsJoint physicsJoint);
```

### Parameters

| Parameter | Description |
| --- | --- |
| physicsJoint | The base joint to cast. |

### Description

Create a [PhysicsWheelJoint](LowLevelPhysics2D.PhysicsWheelJoint.md) from the specified base joint.
The provided joint must be a joint type of [PhysicsJoint.JointType.WheelJoint](LowLevelPhysics2D.PhysicsJoint.JointType.WheelJoint.md).
