---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody-angularDamping.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody-angularDamping.html"
source_sha256: 23f1fb6c2a04882f920a2786b23987bcc09d125e5c062b12f0a124d9586b474d
---

# [Rigidbody](Rigidbody.md).angularDamping

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public float angularDamping;
```

### Description

The angular damping of the object.

Angular damping can be used to slow down the rotation of an object.
The higher the damping the more the rotation slows down.

```csharp
using UnityEngine;
using UnityEngine.InputSystem;

public class ExampleClass : MonoBehaviour
{
    public Rigidbody rb;

    void Start()
    {
        rb = GetComponent<Rigidbody>();
    }

    // Get a wild spin under control when the user
    // presses the spacebar.
    void Update()
    {
        if (Keyboard.current.spaceKey.wasPressedThisFrame)
            rb.angularDamping = 0.8F;
        else
            rb.angularDamping = 0;
    }
}
```
