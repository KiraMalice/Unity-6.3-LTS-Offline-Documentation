---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.SetDriveTargetVelocities.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.SetDriveTargetVelocities.html"
source_sha256: 0525da669489667ccaf09f63f0d808faf22784ec8c0231e4766b379b1892b132
---

# [ArticulationBody](ArticulationBody.md).SetDriveTargetVelocities

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public void SetDriveTargetVelocities(List<float> targetVelocities);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetVelocities | Supplied list of floats used to set the joint drive target velocities. |

### Description

Assigns articulation body joint drive target velocities for the entire hierarchy of bodies.

This sets joint drive target velocities in the reduced coordinate space for the entire articulation hierarchy starting from root using the supplied list of floats.
Every joint drive target velocity DOF is represented by one float value, however depending on the type of the articulation joint there might be zero, one or 3 DOFs per joint.
The exact location of the data to be set in the supplied list for the specific articulation body can be found by calling [ArticulationBody.GetDofStartIndices](ArticulationBody.GetDofStartIndices.md) and indexing returned dofStartIndices list by the particular body index via [ArticulationBody.index](ArticulationBody-index.md).
Number of degrees of freedom(DOF) for the articulation body can be found using [ArticulationBody.dofCount](ArticulationBody-dofCount.md).  
  
 Units of measurement - m/s (meters per second) for linear and rad/s (radians per second) for angular motion.  
  
 Additional resources: [index](ArticulationBody-index.md), [GetDofStartIndices](ArticulationBody.GetDofStartIndices.md), [dofCount](ArticulationBody-dofCount.md), [GetDriveTargetVelocities](ArticulationBody.GetDriveTargetVelocities.md).
