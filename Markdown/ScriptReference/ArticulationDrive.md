---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationDrive.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationDrive.html"
source_sha256: 99b40d506d016c51b7819c7605cb8ff6fae448a86c930ed98e0d370a83f4639f
---

# ArticulationDrive

struct in
UnityEngine

/

Implemented in:[UnityEngine.PhysicsModule](UnityEngine.PhysicsModule.md)

## Declaration

```csharp

```

### Description

Drive applies forces and torques to the connected bodies.

Drive moves the body along one degree of freedom, be it a linear motion along a particular axis or a rotational motion around a particular axis. The drive will apply force to the body that is calculated from the current value of the drive, using this formula: F = stiffness \* (currentPosition - target) - damping \* (currentVelocity - targetVelocity). In this formula, currentPosition and currentVelocity are linear position and linear velocity in case of the linear drive. In case of the rotational drive, currentPosition and currentVelocity correspond to the angle and angular velocity respectively.

### Properties

| Property | Description |
| --- | --- |
| [damping](ArticulationDrive-damping.md) | The damping of the spring attached to this drive. |
| [driveType](ArticulationDrive-driveType.md) | Specifies which drive type to use for this drive. |
| [forceLimit](ArticulationDrive-forceLimit.md) | The maximum force this drive can apply to a body. |
| [lowerLimit](ArticulationDrive-lowerLimit.md) | The lower limit of motion for a particular degree of freedom. |
| [stiffness](ArticulationDrive-stiffness.md) | The stiffness of the spring connected to this drive. |
| [target](ArticulationDrive-target.md) | The target value the drive will try to reach. |
| [targetVelocity](ArticulationDrive-targetVelocity.md) | The velocity of the body this drive will try to reach. |
| [upperLimit](ArticulationDrive-upperLimit.md) | The upper limit of motion for a particular degree of freedom. |
