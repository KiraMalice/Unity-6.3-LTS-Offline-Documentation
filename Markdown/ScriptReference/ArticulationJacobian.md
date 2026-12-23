---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationJacobian.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationJacobian.html"
source_sha256: b0630173bb52d182a1cb874d289bd94610f77f9be14a3d6f54d1f351ce59e54a
---

# ArticulationJacobian

struct in
UnityEngine

/

Implemented in:[UnityEngine.PhysicsModule](UnityEngine.PhysicsModule.md)

## Declaration

```csharp

```

### Description

The floating point dense Jacobian matrix of the articulation body hierarchy.

Jacobian matrix is important concept used in robotics and inverse kinematics.
Multiplication with the Jacobian matrix maps the reduced coordinate space joint velocities of the articulated body to world space velocities.
Also can be used for inverse kinematics, because it can provide relation between joint velocities and end effector velocities of the articulated body.
Additional resources: [ArticulationBody.GetDenseJacobian](ArticulationBody.GetDenseJacobian.md).

### Properties

| Property | Description |
| --- | --- |
| [columns](ArticulationJacobian-columns.md) | Number of columns of the matrix is equal to the total number of all joint degrees of freedom(DOF), plus 6 if ArticulationBody.immovable is false. |
| [elements](ArticulationJacobian-elements.md) | List of floats representing Jacobian matrix. |
| [rows](ArticulationJacobian-rows.md) | Number of rows of the matrix is equal to the number of articulation bodies in hierarchy times 6: 3 rows of linear/positional DOF and 3 rows of angular/rotational DOF for each body. |
| [this[int,int]](ArticulationJacobian.Index_operator.md) | Gets the [row, col] element of the matrix. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ArticulationJacobian](ArticulationJacobian-ctor.md) | Initializes nRows X nCols Jacobian matrix to zeroes. |
