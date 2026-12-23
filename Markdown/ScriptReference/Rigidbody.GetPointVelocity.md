---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody.GetPointVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody.GetPointVelocity.html"
source_sha256: c13babdcf975044c15ce7ca20bf4da139f307e7991f135fc273b051a02045240
---

# [Rigidbody](Rigidbody.md).GetPointVelocity

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public Vector3 GetPointVelocity(Vector3 worldPoint);
```

### Description

The velocity of the rigidbody at the point `worldPoint` in global space.

GetPointVelocity will take the angularVelocity of the rigidbody into account when calculating the velocity.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Rigidbody rb;

    void Start()
    {
        rb = GetComponent<Rigidbody>();
    }

    // Get the velocity of a wheel, specified by its position in local space.
    Vector3 CalcWheelVelocity(Vector3 localWheelPos)
    {
        return rb.GetPointVelocity(transform.TransformPoint(localWheelPos));
    }
}
```
