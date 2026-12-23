---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody-maxJointVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody-maxJointVelocity.html"
source_sha256: 6abcb832a828217010114be386033e7f653661b66af191c83ab44691f698877b
---

# [ArticulationBody](ArticulationBody.md).maxJointVelocity

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public float maxJointVelocity;
```

### Description

The maximum joint velocity of the articulation body joint in reduced coordinates.

This value is applied to the body before the simulation step. This means that after the simulation frame the velocity might exceed the set maximum. To limit velocity more realistically from a physics perspective, use [ArticulationDrive.forceLimit](ArticulationDrive-forceLimit.md) to limit how much force the drive applies to the joint.
  
Units of measurement - m/s (meters per second) for linear and rad/s (radians per second) for angular motion.
