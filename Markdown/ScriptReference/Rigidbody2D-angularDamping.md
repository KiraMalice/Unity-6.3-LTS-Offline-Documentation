---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D-angularDamping.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D-angularDamping.html"
source_sha256: f6a718b694dc8683ce49f904f74109fd988a6bf5acc4225431a17a7ad65561bb
---

# [Rigidbody2D](Rigidbody2D.md).angularDamping

## Declaration

```csharp
public float angularDamping;
```

### Description

The angular damping of the Rigidbody2D angular velocity.

Damping can be used to reduce the [Rigidbody2D.angularVelocity](Rigidbody2D-angularVelocity.md) (angular speed) of a [Rigidbody2D](Rigidbody2D.md) over time.  
  
Zero indicates that no damping should be used whereas higher values increase the damping, effectively slowing down the rotational movement faster. Unlike contact friction, angular damping is always applied.  
  
**Note:** The following formula is how the angular damping is applied `angularVelocity *= 1.0f / ( 1.0f + simulation-time-step * angularDamping )`  
  
Additional resources: [Rigidbody2D.linearDamping](Rigidbody2D-linearDamping.md).

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    private Rigidbody2D rb;

    void Start()
    {
        rb = GetComponent<Rigidbody2D>();

        // Start the object spining fast.
        rb.angularVelocity = 45f;

        // Turn-off the angular damping.
        rb.angularDamping = 0f;
    }

 
    void Update()
    {
        // Set a large angular damping to slow down the spin fast.
        if (Input.GetKeyDown("space"))
            rb.angularDamping = 0.8f;
    }
}
```
