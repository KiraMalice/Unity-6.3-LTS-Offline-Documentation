---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Gyroscope-userAcceleration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Gyroscope-userAcceleration.html"
source_sha256: e39de72efd28b5b56b6864de63ce6e09a7573c0464ab3106150a51e8a94eb4a8
---

# [Gyroscope](Gyroscope.md).userAcceleration

## Declaration

```csharp
public Vector3 userAcceleration;
```

### Description

Returns the acceleration that the user is giving to the device.

The significance of this value is that the effect of gravity (which is also detected by the accelerometer)
has been removed to leave just the acceleration from the user's movements.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    Vector3 forceVec;
    Rigidbody rb;

    void Start()
    {
        rb = GetComponent<Rigidbody>();
    }

    void FixedUpdate()
    {
        // Apply forces to an object to match the side-to-side acceleration
        // the user is giving to the device.
        rb.AddForce(Input.gyro.userAcceleration.x * forceVec);
    }
}
```
