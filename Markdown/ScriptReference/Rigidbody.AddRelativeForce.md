---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody.AddRelativeForce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody.AddRelativeForce.html"
source_sha256: 6fccde0024a711d94ee18cb9ee292200672ea4d74cf11154f2ca39e5c27103d1
---

# [Rigidbody](Rigidbody.md).AddRelativeForce

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public void AddRelativeForce(Vector3 force,
ForceMode mode = ForceMode.Force);
```

### Parameters

| Parameter | Description |
| --- | --- |
| force | Force vector in local coordinates. |

### Description

Adds a force to the rigidbody relative to its coordinate system.

Force can be applied only to an active rigidbody. If a GameObject is inactive, AddRelativeForce has no effect.  
  
Wakes up the Rigidbody by default. If the force size is zero then the Rigidbody will not be woken up.  
  
For more information on how ForceMode affects velocity, see [Rigidbody.AddForce](Rigidbody.AddForce.md).  
  
Additional resources: [AddForce](Rigidbody.AddForce.md), [AddForceAtPosition](Rigidbody.AddForceAtPosition.md), [AddRelativeTorque](Rigidbody.AddRelativeTorque.md).

```csharp
using UnityEngine;
using System.Collections;

// Add a thrust force to push an object in its current forward
// direction (to simulate a rocket motor, say).
public class ExampleClass : MonoBehaviour
{
    public float thrust;
    public Rigidbody rb;
    void Start()
    {
        rb = GetComponent<Rigidbody>();
    }

    void FixedUpdate()
    {
        rb.AddRelativeForce(Vector3.forward * thrust);
    }
}
```

---

## Declaration

```csharp
public void AddRelativeForce(float x,
float y,
float z,
ForceMode mode = ForceMode.Force);
```

### Parameters

| Parameter | Description |
| --- | --- |
| x | Size of force along the local x-axis. |
| y | Size of force along the local y-axis. |
| z | Size of force along the local z-axis. |

### Description

Adds a force to the rigidbody relative to its coordinate system.

Force can be applied only to an active rigidbody. If a GameObject is inactive, AddRelativeForce has no effect.  
  
Wakes up the Rigidbody by default. If the force size is zero then the Rigidbody will not be woken up.
