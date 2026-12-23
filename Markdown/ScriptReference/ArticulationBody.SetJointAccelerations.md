---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.SetJointAccelerations.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.SetJointAccelerations.html"
source_sha256: 720a161107535c5e7081058e7650f5500ba1276f9fd8d995df753570c026e5bd
---

**Removed**

# [ArticulationBody](ArticulationBody.md).SetJointAccelerations

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
Obsolete 


public void SetJointAccelerations(List<float> accelerations);
```

### Parameters

| Parameter | Description |
| --- | --- |
| accelerations | Supplied list of floats used to set the joint accelerations. |

### Description

Assigns articulation body joint accelerations for the entire hierarchy of bodies.

This sets joint accelerations in the reduced coordinate space for the entire articulation hierarchy starting from root using the supplied list of floats.
Every joint acceleration DOF is represented by one float value, however depending on the type of the articulation joint there might be zero, one or 3 DOFs per joint.
The exact location of the data to be set in the supplied list for the specific articulation body can be found by calling [ArticulationBody.GetDofStartIndices](ArticulationBody.GetDofStartIndices.md) and indexing returned dofStartIndices list by the particular body index via [ArticulationBody.index](ArticulationBody-index.md).
Number of degrees of freedom(DOF) for the articulation body can be found using [ArticulationBody.dofCount](ArticulationBody-dofCount.md).  
  
 Units of measurement - m/s^2 (meters per second squared) for linear and rad/s^2 (radians per second squared) for angular motion.  
  
 Additional resources: [index](ArticulationBody-index.md), [GetDofStartIndices](ArticulationBody.GetDofStartIndices.md), [dofCount](ArticulationBody-dofCount.md), [GetJointAccelerations](ArticulationBody.GetJointAccelerations.md).
