---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody-centerOfMass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody-centerOfMass.html"
source_sha256: 67394be27f8c40bf928719844ecdf42cee1fb821ca129cc386831960c3e038a6
---

# [Rigidbody](Rigidbody.md).centerOfMass

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public Vector3 centerOfMass;
```

### Description

The center of mass relative to the transform's origin.

If you don't set the center of mass from a script it will be calculated automatically from all colliders attached to the rigidbody. After a custom center of mass set, it will no longer be recomputed automatically on modifications such as adding or removing colliders, translating them, scaling etc. To revert back to the automatically computed center of mass, use [Rigidbody.ResetCenterOfMass](Rigidbody.ResetCenterOfMass.md).  
  
Setting the center of mass is often useful when simulating cars to make them more stable.
A car with a lower center of mass is less likely to topple over.  
  
Note: `centerOfMass` is relative to the transform's position and rotation, but will not reflect the transform's scale!

```csharp
// Expose center of mass to allow it to be set from
// the inspector.
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Vector3 com;
    public Rigidbody rb;

    void Start()
    {
        rb = GetComponent<Rigidbody>();
        rb.centerOfMass = com;
    }
}
```
