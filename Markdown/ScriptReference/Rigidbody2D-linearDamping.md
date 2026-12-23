---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D-linearDamping.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D-linearDamping.html"
source_sha256: e928240c3287eb8a4aba985b77c3ddc7f26ed0a6a64327a4588cd910bf920cd1
---

# [Rigidbody2D](Rigidbody2D.md).linearDamping

## Declaration

```csharp
public float linearDamping;
```

### Description

The linear damping of the Rigidbody2D linear velocity.

Damping can be used to reduce the magnitude of the [Rigidbody2D.linearVelocity](Rigidbody2D-linearVelocity.md) (linear speed) of a [Rigidbody2D](Rigidbody2D.md) over time.  
  
Zero indicates that no damping should be used whereas higher values increase the damping, effectively slowing down the linear motion faster. Unlike contact friction, linear damping is always applied.  
  
**Note:** The following formula is how the linear damping is applied: `linearVelocity *= 1.0f / ( 1.0f + simulation-time-step * linearDamping )`  
  
Additional resources: [Rigidbody2D.angularDamping](Rigidbody2D-angularDamping.md).

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    private Rigidbody2D rb;

    void Start()
    {
        rb = GetComponent<Rigidbody2D>();
    }

    void Update()
    {
        if (Input.GetButton("Fire1"))
            OpenParachute();

        if (Input.GetButton("space"))
            CloseParachute();
    }

    void OpenParachute()
    {
        // Set a large damping to simulate an open parachute.
        rb.linearDamping = 20f;
    }

    void CloseParachute()
    {
        // Turn-off damping to simulate a closed parachute.
        rb.linearDamping = 0f;
    }
}
```
