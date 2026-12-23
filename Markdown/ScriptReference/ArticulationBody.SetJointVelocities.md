---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.SetJointVelocities.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.SetJointVelocities.html"
source_sha256: 273aa77bef26003e49f41df004f8fdfe4938d8c1d20d96cea7f4ce9a485d7f04
---

# [ArticulationBody](ArticulationBody.md).SetJointVelocities

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public void SetJointVelocities(List<float> velocities);
```

### Parameters

| Parameter | Description |
| --- | --- |
| velocities | Supplied list of floats used to set the joint velocities. |

### Description

Assigns articulation body joint velocities for the entire hierarchy of bodies.

This sets joint velocities in the reduced coordinate space for the entire articulation hierarchy starting from root using the supplied list of floats.
Every joint velocity DOF is represented by one float value, however depending on the type of the articulation joint there might be zero, one or 3 DOFs per joint.
The exact location of the data to be set in the supplied list for the specific articulation body can be found by calling [ArticulationBody.GetDofStartIndices](ArticulationBody.GetDofStartIndices.md) and indexing returned dofStartIndices list by the particular body index via [ArticulationBody.index](ArticulationBody-index.md).
Number of degrees of freedom(DOF) for the articulation body can be found using [ArticulationBody.dofCount](ArticulationBody-dofCount.md).  
  
 Units of measurement - m/s (meters per second) for linear and rad/s (radians per second) for angular motion.  
  
 Additional resources: [index](ArticulationBody-index.md), [GetDofStartIndices](ArticulationBody.GetDofStartIndices.md), [dofCount](ArticulationBody-dofCount.md), [GetJointVelocities](ArticulationBody.GetJointVelocities.md).
