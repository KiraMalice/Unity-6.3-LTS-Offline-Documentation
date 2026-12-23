---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody-inertiaTensorRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody-inertiaTensorRotation.html"
source_sha256: 2dc097a21a2e69513118ea891197a10ac240f3c198e06aec2be6b77f2b54142c
---

# [Rigidbody](Rigidbody.md).inertiaTensorRotation

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public Quaternion inertiaTensorRotation;
```

### Description

The rotation of the inertia tensor.

If you don't set inertia tensor rotation from a script it will be calculated automatically from all colliders attached to the rigidbody.

```csharp
// Resets the inertia tensor to be the coordinate system of the transform

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void ResetTensor()
    {
        GetComponent<Rigidbody>().inertiaTensorRotation = Quaternion.identity;
    }
}
```
