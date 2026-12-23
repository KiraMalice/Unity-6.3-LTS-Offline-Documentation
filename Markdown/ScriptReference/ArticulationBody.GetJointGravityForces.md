---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.GetJointGravityForces.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.GetJointGravityForces.html"
source_sha256: 8b9ffe6484c6f76091614c251902b39c92faacc32facabeed3b6563a5477796d
---

# [ArticulationBody](ArticulationBody.md).GetJointGravityForces

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public int GetJointGravityForces(List<float> forces);
```

### Parameters

| Parameter | Description |
| --- | --- |
| forces | Supplied list of floats to store the counteracting gravity force data. |

### Returns

**int**
Total degrees of freedom (DOF) for the entire hierarchy of articulation bodies.

### Description

Fills the supplied list of floats with forces required to counteract gravity for each Articulation Body in the articulation.

This returns the forces required to counteract gravity in the reduced coordinate space for the entire articulation hierarchy starting from root to the supplied list of floats.
Every joint drive force DOF is represented by one float value. Depending on the type of the articulation joint there might be zero, one or three DOFs per joint.
To find the exact location of the data in the resulting list for the specific articulation body, call [ArticulationBody.GetDofStartIndices](ArticulationBody.GetDofStartIndices.md) and index the returned dofStartIndices list by the particular body index via [ArticulationBody.index](ArticulationBody-index.md).
To find the number of DOF for the articulation body, use [ArticulationBody.dofCount](ArticulationBody-dofCount.md).   
ArticulationDrives and potential damping terms are not considered in the computation (for example, linear/angular damping or joint friction).   
  
  
 Units of measurement - N (newtons) for linear and Nm (newton-meters) for angular motion.  
  
 Additional resources: [index](ArticulationBody-index.md), [GetDofStartIndices](ArticulationBody.GetDofStartIndices.md), [dofCount](ArticulationBody-dofCount.md), [SetDriveTargets](ArticulationBody.SetDriveTargets.md).
