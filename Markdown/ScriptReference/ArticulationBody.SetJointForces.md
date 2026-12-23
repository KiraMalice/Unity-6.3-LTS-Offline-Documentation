---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.SetJointForces.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.SetJointForces.html"
source_sha256: af4171cdd9c46f823311283ad3698c449fbf2a89690e4349fd215b8a36960a8b
---

# [ArticulationBody](ArticulationBody.md).SetJointForces

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public void SetJointForces(List<float> forces);
```

### Parameters

| Parameter | Description |
| --- | --- |
| forces | Supplied list of floats used to set the joint forces. |

### Description

Assigns articulation body joint forces for the entire hierarchy of bodies.

This sets joint forces in the reduced coordinate space for the entire articulation hierarchy starting from root using the supplied list of floats.
Every joint force DOF is represented by one float value, however depending on the type of the articulation joint there might be zero, one or 3 DOFs per joint.
The exact location of the data to be set in the supplied list for the specific articulation body can be found by calling [ArticulationBody.GetDofStartIndices](ArticulationBody.GetDofStartIndices.md) and indexing returned dofStartIndices list by the particular body index via [ArticulationBody.index](ArticulationBody-index.md).
Number of degrees of freedom(DOF) for the articulation body can be found using [ArticulationBody.dofCount](ArticulationBody-dofCount.md).  
  
 Units of measurement - N (newtons) for linear and Nm (newton-meters) for angular motion.  
  
 Additional resources: [index](ArticulationBody-index.md), [GetDofStartIndices](ArticulationBody.GetDofStartIndices.md), [dofCount](ArticulationBody-dofCount.md), [GetJointForces](ArticulationBody.GetJointForces.md).
