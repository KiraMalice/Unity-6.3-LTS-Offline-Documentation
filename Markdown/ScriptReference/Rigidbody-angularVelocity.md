---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody-angularVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody-angularVelocity.html"
source_sha256: 775b209de731ae4ffeddc4519f76a95ff0ea61617ac485ae715bfa9f021b9f1f
---

# [Rigidbody](Rigidbody.md).angularVelocity

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public Vector3 angularVelocity;
```

### Description

The angular velocity vector of the rigidbody measured in radians per second.

In most cases you should not modify it directly, as this can result in unrealistic behaviour. Note that if the Rigidbody has rotational constraints set, the corresponding angular velocity components are set to zero in the mass space (ie relative to the inertia tensor rotation) at the time of the call. Additionally, setting the angular velocity of a kinematic rigidbody is not allowed and will have no effect.

```csharp
using UnityEngine;
using UnityEngine.InputSystem;

// The angular velocity around the y-axis is 2 radians per second.
// If the GameObject starts facing forward, it will complete about 1 full rotation every 3.14 seconds.
public class ExampleClass : MonoBehaviour
{
    public Rigidbody rb;
    public float spinSpeed = 2f;

    void Start()
    {
        rb = GetComponent<Rigidbody>();
    }

    void Update()
    {
        if (Keyboard.current.spaceKey.wasPressedThisFrame)
        {
            // Start spinning around y-axis
            rb.angularVelocity = new Vector3(0, spinSpeed, 0);
        }
    }
}
```
