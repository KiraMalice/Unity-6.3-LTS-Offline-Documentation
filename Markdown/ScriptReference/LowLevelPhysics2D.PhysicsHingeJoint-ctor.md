---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsHingeJoint-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsHingeJoint-ctor.html"
source_sha256: bec86f0e404199ab92c21fe27a4533d7a36324a0d0e238affde7f2e04e6e4c83
---

# PhysicsHingeJoint Constructor

## Declaration

```csharp
public PhysicsHingeJoint(LowLevelPhysics2D.PhysicsJoint physicsJoint);
```

### Parameters

| Parameter | Description |
| --- | --- |
| physicsJoint | The base joint to cast. |

### Description

Create a [PhysicsHingeJoint](LowLevelPhysics2D.PhysicsHingeJoint.md) from the specified base joint.
The provided joint must be a joint type of [PhysicsJoint.JointType.HingeJoint](LowLevelPhysics2D.PhysicsJoint.JointType.HingeJoint.md).
