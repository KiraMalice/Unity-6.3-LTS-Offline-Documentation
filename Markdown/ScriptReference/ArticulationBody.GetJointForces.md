---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.GetJointForces.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.GetJointForces.html"
source_sha256: b3b4db1bc7dca82924394bf7446aac949bce66cfe9dafe35164e143bb7706648
---

# [ArticulationBody](ArticulationBody.md).GetJointForces

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public int GetJointForces(List<float> forces);
```

### Parameters

| Parameter | Description |
| --- | --- |
| forces | Supplied list of floats to read back and store the joint forces data. |

### Returns

**int**
Total degrees of freedom for the entire hierarchy of articulation bodies.

### Description

Reads back articulation body joint forces of the entire hierarchy to the supplied list of floats .

This returns joint forces in the reduced coordinate space for the entire articulation hierarchy starting from root to the supplied list of floats.
Every joint force DOF is represented by one float value, however depending on the type of the articulation joint there might be zero, one or 3 DOFs per joint.
The exact location of the data in resulting list for the specific articulation body can be found by calling [ArticulationBody.GetDofStartIndices](ArticulationBody.GetDofStartIndices.md) and indexing returned dofStartIndices list by the particular body index via [ArticulationBody.index](ArticulationBody-index.md).
Number of degrees of freedom for the articulation body can be found using [ArticulationBody.dofCount](ArticulationBody-dofCount.md).  
  
 Units of measurement - N (newtons) for linear and Nm (newton-meters) for angular motion.  
  
 Additional resources: [index](ArticulationBody-index.md), [GetDofStartIndices](ArticulationBody.GetDofStartIndices.md), [dofCount](ArticulationBody-dofCount.md), [SetJointForces](ArticulationBody.SetJointForces.md).
