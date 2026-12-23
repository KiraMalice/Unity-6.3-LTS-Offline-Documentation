---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.SetJointPositions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.SetJointPositions.html"
source_sha256: ba0fb7df1a98e12858bb62bb22afc6108c7ba203a784e5383f598e1499202594
---

# [ArticulationBody](ArticulationBody.md).SetJointPositions

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public void SetJointPositions(List<float> positions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| positions | Supplied list of floats used to set the joint positions. |

### Description

Assigns articulation body joint positions for the entire hierarchy of bodies.

This sets joint positions in the reduced coordinate space for the entire articulation hierarchy starting from root using the supplied list of floats.
Every joint position DOF is represented by one float value, however depending on the type of the articulation joint there might be zero, one or 3 DOFs per joint.
The exact location of the data to be set in the supplied list for the specific articulation body can be found by calling [ArticulationBody.GetDofStartIndices](ArticulationBody.GetDofStartIndices.md) and indexing returned dofStartIndices list by the particular body index via [ArticulationBody.index](ArticulationBody-index.md).
Number of degrees of freedom(DOF) for the articulation body can be found using [ArticulationBody.dofCount](ArticulationBody-dofCount.md).  
  
 Units of measurement - meters for linear and radians for angular motion.  
  
 Additional resources: [index](ArticulationBody-index.md), [GetDofStartIndices](ArticulationBody.GetDofStartIndices.md), [dofCount](ArticulationBody-dofCount.md), [GetJointPositions](ArticulationBody.GetJointPositions.md).
