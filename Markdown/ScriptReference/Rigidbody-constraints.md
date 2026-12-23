---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody-constraints.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody-constraints.html"
source_sha256: 51d017590313097c98d77ea1700947e84c445e9c30c3078e53bb9638e2971237
---

# [Rigidbody](Rigidbody.md).constraints

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public RigidbodyConstraints constraints;
```

### Description

Controls which degrees of freedom are allowed for the simulation of this Rigidbody.

By default this is set to [RigidbodyConstraints.None](RigidbodyConstraints.None.md), allowing rotation and movement along all axes.
In some cases, you may want to constrain a [Rigidbody](Rigidbody.md) to only move or rotate along some axes, for
example when developing 2D games. You can use the bitwise OR operator to combine multiple
constraints.  
  
Note that position constraints are applied in World space, and rotation constraints are applied in the inertia space (relative to [Rigidbody.inertiaTensorRotation](Rigidbody-inertiaTensorRotation.md)).

```csharp
//Attach this script to a GameObject.
//Attach a Rigidbody to the GameObject by clicking the GameObject in the Hierarchy and
//clicking the Add Component button. Search for Rigidbody in the field and select
//it when shown.

using UnityEngine;

public class Example : MonoBehaviour
{
    Rigidbody m_Rigidbody;

    void Start()
    {
        m_Rigidbody = GetComponent<Rigidbody>();
        //This locks the RigidBody so that it does not move or rotate in the Z axis.
        m_Rigidbody.constraints = RigidbodyConstraints.FreezePositionZ | RigidbodyConstraints.FreezeRotationZ;
    }
}
```
