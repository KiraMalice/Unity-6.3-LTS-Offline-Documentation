---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.GetJointAccelerations.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.GetJointAccelerations.html"
source_sha256: e22a70e5ca5bef713063755b0d96b996545d85b1e77c480aae5dd0c32a8a1b0c
---

# [ArticulationBody](ArticulationBody.md).GetJointAccelerations

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public int GetJointAccelerations(List<float> accelerations);
```

### Parameters

| Parameter | Description |
| --- | --- |
| accelerations | Supplied list of floats to read back and store the joint accelerations data. |

### Returns

**int**
Total degrees of freedom for the entire hierarchy of articulation bodies.

### Description

Reads back articulation body joint accelerations of the entire hierarchy to the supplied list of floats .

This returns joint accelerations in the reduced coordinate space for the entire articulation hierarchy starting from root to the supplied list of floats.
Every joint acceleration DOF is represented by one float value, however depending on the type of the articulation joint there might be zero, one or 3 DOFs per joint.
The exact location of the data in resulting list for the specific articulation body can be found by calling [ArticulationBody.GetDofStartIndices](ArticulationBody.GetDofStartIndices.md) and indexing returned dofStartIndices list by the particular body index via [ArticulationBody.index](ArticulationBody-index.md).
Number of degrees of freedom for the articulation body can be found using [ArticulationBody.dofCount](ArticulationBody-dofCount.md).  
  
 Units of measurement - m/s^2 (meters per second squared) for linear and rad/s^2 (radians per second squared) for angular motion.  
  
 Additional resources: [index](ArticulationBody-index.md), [GetDofStartIndices](ArticulationBody.GetDofStartIndices.md), [dofCount](ArticulationBody-dofCount.md), [SetJointAccelerations](ArticulationBody.SetJointAccelerations.md).
