---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.GetDenseJacobian.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.GetDenseJacobian.html"
source_sha256: 9e3dc5c1b641a942906469f47ccb46cef3f7ce0cc25972106f751bbbe16ded40
---

# [ArticulationBody](ArticulationBody.md).GetDenseJacobian

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public int GetDenseJacobian(ref ArticulationJacobian jacobian);
```

### Parameters

| Parameter | Description |
| --- | --- |
| jacobian | Supplied struct to read back and store Jacobian matrix values. |

### Returns

**int**
Number of elements in Jacobian matrix.

### Description

Calculates and writes dense Jacobian matrix of the articulation body hierarchy to the supplied struct.

This calculates dense Jacobian matrix of the entire articulation body hierarchy starting from root articulation body.
Number of rows [ArticulationJacobian.rows](ArticulationJacobian-rows.md) of the matrix is equal to the number of articulation bodies in hierarchy times 6: 3 rows of linear/positional DOF and 3 rows of angular/rotational DOF for each body.
Number of columns [ArticulationJacobian.columns](ArticulationJacobian-columns.md) of the matrix is equal to the total number of all joints degrees of freedom(DOF), plus 6 if [ArticulationBody.immovable](ArticulationBody-immovable.md) is false.
Additional resources: [index](ArticulationBody-index.md), [ArticulationJacobian](ArticulationJacobian.md), [GetDofStartIndices](ArticulationBody.GetDofStartIndices.md).
