---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody.GetRelativePointVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody.GetRelativePointVelocity.html"
source_sha256: c86c48c5ccbfe5d8440f4d563be6286904b6318351ef22f476ee084766679424
---

# [Rigidbody](Rigidbody.md).GetRelativePointVelocity

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public Vector3 GetRelativePointVelocity(Vector3 relativePoint);
```

### Description

The velocity relative to the rigidbody at the point `relativePoint`.

GetRelativePointVelocity will take the angularVelocity of the rigidbody into account when calculating the velocity.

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
    // This method assumes that the wheel is a child of the Rigidbody, or that the wheel translates relative to the Rigidbody. 
    Vector3 CalcWheelVelocity(Vector3 localWheelPos)
    {
        return rb.GetRelativePointVelocity(localWheelPos);
    }
}
```
