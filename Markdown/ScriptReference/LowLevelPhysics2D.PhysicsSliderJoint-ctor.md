---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsSliderJoint-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsSliderJoint-ctor.html"
source_sha256: 0aa55d3587791a3a1aac77d8dc7d7ba73faa25d1641994cbed3854c425ae47e0
---

# PhysicsSliderJoint Constructor

## Declaration

```csharp
public PhysicsSliderJoint(LowLevelPhysics2D.PhysicsJoint physicsJoint);
```

### Parameters

| Parameter | Description |
| --- | --- |
| physicsJoint | The base joint to cast. |

### Description

Create a [PhysicsSliderJoint](LowLevelPhysics2D.PhysicsSliderJoint.md) from the specified base joint.
The provided joint must be a joint type of [PhysicsJoint.JointType.SliderJoint](LowLevelPhysics2D.PhysicsJoint.JointType.SliderJoint.md).
