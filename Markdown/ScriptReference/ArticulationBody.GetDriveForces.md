---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.GetDriveForces.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.GetDriveForces.html"
source_sha256: b28619e3ca71c9610dc8c3f2138112be8c6f868c27381c81ce5c341a8b720c3e
---

# [ArticulationBody](ArticulationBody.md).GetDriveForces

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public int GetDriveForces(List<float> forces);
```

### Parameters

| Parameter | Description |
| --- | --- |
| forces | Supplied list of floats to store the drive force data. |

### Returns

**int**
Total degrees of freedom (DOF) for the entire hierarchy of Articulation Bodies.

### Description

Reads the entire hierarchy of Articulation Bodies and fills the supplied list of floats with Articulation Drive forces.

This returns Articulation Drive forces in the reduced coordinate space for the entire Articulation hierarchy starting from the root to the supplied list of floats.
Every drive force DOF is represented by one float value. However, there might be zero, one or three DOFs per joint, depending on the type of the articulation joint.
To find the exact location of the data in the resulting list for the specific Articulation Body, call [ArticulationBody.GetDofStartIndices](ArticulationBody.GetDofStartIndices.md) and index the returned dofStartIndices list by the particular body index with [ArticulationBody.index](ArticulationBody-index.md).
To find the number of DOF for the Articulation Body, use [ArticulationBody.dofCount](ArticulationBody-dofCount.md).  
  
 Additional resources: [index](ArticulationBody-index.md), [GetDofStartIndices](ArticulationBody.GetDofStartIndices.md), [dofCount](ArticulationBody-dofCount.md), [SetJointForces](ArticulationBody.SetJointForces.md).
