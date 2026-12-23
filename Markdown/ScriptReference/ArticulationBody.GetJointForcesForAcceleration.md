---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.GetJointForcesForAcceleration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.GetJointForcesForAcceleration.html"
source_sha256: c1b39690bb880ee199dff00f789ff9c88423869ec080bafac2c4232202197c69
---

# [ArticulationBody](ArticulationBody.md).GetJointForcesForAcceleration

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public ArticulationReducedSpace GetJointForcesForAcceleration(ArticulationReducedSpace acceleration);
```

### Parameters

| Parameter | Description |
| --- | --- |
| acceleration | The desired acceleration in reduced space. |

### Returns

**ArticulationReducedSpace**
The forces needed for the body to reach the desired acceleration in reduced space.

### Description

Returns the forces required for the body to reach the provided acceleration in reduced space.

The number of DOF in the provided acceleration must match the DOF count of the inbound joint. The calculation does **not** consider gravity and therefore gravity must be counteracted with [ArticulationBody.GetJointGravityForces](ArticulationBody.GetJointGravityForces.md). ArticulationDrives and potential damping terms are not considered in the computation (for example, linear/angular damping or joint friction).   
The returned forces can then be applied with [ArticulationBody.jointForce](ArticulationBody-jointForce.md).  
  
 Units of measurement - N (newtons) for linear and Nm (newton-meters) for angular motion.
