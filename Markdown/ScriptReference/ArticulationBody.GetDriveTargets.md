---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.GetDriveTargets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.GetDriveTargets.html"
source_sha256: 7d1d6a05926bb9d0773371e96a42dc0b7c6f25c837871f1dd37ebdef43b3b867
---

# [ArticulationBody](ArticulationBody.md).GetDriveTargets

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public int GetDriveTargets(List<float> targets);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targets | Supplied list of floats to read back and store the joint drive targets data. |

### Returns

**int**
Total degrees of freedom for the entire hierarchy of articulation bodies.

### Description

Reads back articulation body joint drive targets of the entire hierarchy to the supplied list of floats.

This returns joint drive targets in the reduced coordinate space for the entire articulation hierarchy starting from root to the supplied list of floats.
Every joint drive target DOF is represented by one float value, however depending on the type of the articulation joint there might be zero, one or 3 DOFs per joint.
The exact location of the data in resulting list for the specific articulation body can be found by calling [ArticulationBody.GetDofStartIndices](ArticulationBody.GetDofStartIndices.md) and indexing returned dofStartIndices list by the particular body index via [ArticulationBody.index](ArticulationBody-index.md).
Number of degrees of freedom for the articulation body can be found using [ArticulationBody.dofCount](ArticulationBody-dofCount.md).  
  
 Units of measurement - meters for linear and radians for angular motion.  
  
 Additional resources: [index](ArticulationBody-index.md), [GetDofStartIndices](ArticulationBody.GetDofStartIndices.md), [dofCount](ArticulationBody-dofCount.md), [SetDriveTargets](ArticulationBody.SetDriveTargets.md).
