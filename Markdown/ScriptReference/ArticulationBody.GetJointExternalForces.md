---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.GetJointExternalForces.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.GetJointExternalForces.html"
source_sha256: ce6ed9e84254dc0166374eb3b071d81ad5ccc192bbdb9109478fbba0113a2bb0
---

# [ArticulationBody](ArticulationBody.md).GetJointExternalForces

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public int GetJointExternalForces(List<float> forces,
float step);
```

### Parameters

| Parameter | Description |
| --- | --- |
| forces | Supplied list of floats to store the counteracting external force data. |
| step | The timestep of the next physics simulation. |

### Returns

**int**
Total degrees of freedom (DOF) for the entire hierarchy of articulation bodies.

### Description

Fills the supplied list of floats with forces required to counteract any existing external forces (applied using [ArticulationBody.AddForce](ArticulationBody.AddForce.md) or [ArticulationBody.AddTorque](ArticulationBody.AddTorque.md)) for each Articulation Body in the articulation.

This returns the forces required to counteract external forces in the reduced coordinate space for the entire articulation hierarchy starting from root to the supplied list of floats. This function utilizes the [ArticulationBody.GetAccumulatedForce](ArticulationBody.GetAccumulatedForce.md) and [ArticulationBody.GetAccumulatedTorque](ArticulationBody.GetAccumulatedTorque.md) methods. As such, you must supply the timestep of the next simulation.   
Every joint drive force DOF is represented by one float value. Depending on the type of the articulation joint, a joint can have zero, one or three DOFs.
To find the exact location of the data in the resulting list for the specific articulation body, call [ArticulationBody.GetDofStartIndices](ArticulationBody.GetDofStartIndices.md) and index the returned dofStartIndices list by the particular body index via [ArticulationBody.index](ArticulationBody-index.md).
To find the number of DOF for the articulation body, use [ArticulationBody.dofCount](ArticulationBody-dofCount.md).   
Gravity, ArticulationDrives and potential damping terms are not considered in the computation (for example, linear/angular damping or joint friction).   
Additional resources: [index](ArticulationBody-index.md), [GetDofStartIndices](ArticulationBody.GetDofStartIndices.md), [dofCount](ArticulationBody-dofCount.md), [SetDriveTargets](ArticulationBody.SetDriveTargets.md).
