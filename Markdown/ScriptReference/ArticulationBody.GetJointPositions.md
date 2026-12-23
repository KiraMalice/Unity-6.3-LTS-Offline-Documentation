---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.GetJointPositions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.GetJointPositions.html"
source_sha256: 4656f5a99e5b8b348bb46768dcc9566ed0933e627bdd29b44cbbf2055c02f091
---

# [ArticulationBody](ArticulationBody.md).GetJointPositions

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public int GetJointPositions(List<float> positions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| positions | Supplied list of floats to read back and store the joint positions data. |

### Returns

**int**
Total degrees of freedom for the entire hierarchy of articulation bodies.

### Description

Reads back articulation body joint positions of the entire hierarchy to the supplied list of floats .

This returns joint positions in the reduced coordinate space for the entire articulation hierarchy starting from root to the supplied list of floats.
Every joint position DOF is represented by one float value, however depending on the type of the articulation joint there might be zero, one or 3 DOFs per joint.
The exact location of the data in resulting list for the specific articulation body can be found by calling [ArticulationBody.GetDofStartIndices](ArticulationBody.GetDofStartIndices.md) and indexing returned dofStartIndices list by the particular body index via [ArticulationBody.index](ArticulationBody-index.md).
Number of degrees of freedom for the articulation body can be found using [ArticulationBody.dofCount](ArticulationBody-dofCount.md).  
  
 Units of measurement - meters for linear and radians for angular motion.  
  
 Additional resources: [index](ArticulationBody-index.md), [GetDofStartIndices](ArticulationBody.GetDofStartIndices.md), [dofCount](ArticulationBody-dofCount.md), [SetJointPositions](ArticulationBody.SetJointPositions.md).
