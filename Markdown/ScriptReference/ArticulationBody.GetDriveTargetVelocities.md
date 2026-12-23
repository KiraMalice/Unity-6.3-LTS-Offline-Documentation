---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.GetDriveTargetVelocities.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.GetDriveTargetVelocities.html"
source_sha256: acdf919446d7025654004814b13170bd4a3cffb11716f507d8a492b3bd960464
---

# [ArticulationBody](ArticulationBody.md).GetDriveTargetVelocities

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public int GetDriveTargetVelocities(List<float> targetVelocities);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetVelocities | Supplied list of floats to read back and store the joint drive target velocities data. |

### Returns

**int**
Total degrees of freedom for the entire hierarchy of articulation bodies.

### Description

Reads back articulation body joint drive target velocities of the entire hierarchy to the supplied list of floats .

This returns joint drive target velocities in the reduced coordinate space for the entire articulation hierarchy starting from root to the supplied list of floats.
Every joint target velocity DOF is represented by one float value, however depending on the type of the articulation joint there might be zero, one or 3 DOFs per joint.
The exact location of the data in resulting list for the specific articulation body can be found by calling [ArticulationBody.GetDofStartIndices](ArticulationBody.GetDofStartIndices.md) and indexing returned dofStartIndices list by the particular body index via [ArticulationBody.index](ArticulationBody-index.md).
Number of degrees of freedom for the articulation body can be found using [ArticulationBody.dofCount](ArticulationBody-dofCount.md).  
  
 Units of measurement - m/s (meters per second) for linear and rad/s (radians per second) for angular motion.  
  
 Additional resources: [index](ArticulationBody-index.md), [GetDofStartIndices](ArticulationBody.GetDofStartIndices.md), [dofCount](ArticulationBody-dofCount.md), [SetDriveTargets](ArticulationBody.SetDriveTargets.md).
