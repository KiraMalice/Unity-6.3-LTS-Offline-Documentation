---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D-linearVelocityX.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D-linearVelocityX.html"
source_sha256: b578e469b9530c4fa0f9f5e47185fa1f8c72a67bc5e3ddfb3b4a698b52454a97
---

# [Rigidbody2D](Rigidbody2D.md).linearVelocityX

## Declaration

```csharp
public float linearVelocityX;
```

### Description

The X component of the linear velocity of the Rigidbody2D in world-units per second.

The linear velocity is specified as a [Vector2](Vector2.md) with components in the X and Y directions (there is no Z direction in 2D physics).  
  
This property lets you read and write only the X component of the [Rigidbody2D.linearVelocity](Rigidbody2D-linearVelocity.md) without affecting the Y component of the [Rigidbody2D.linearVelocity](Rigidbody2D-linearVelocity.md). This is convenient when dealing with X and Y directions in isolation.  
  
Additional resources: [Rigidbody2D.linearVelocity](Rigidbody2D-linearVelocity.md) and [Rigidbody2D.linearVelocityY](Rigidbody2D-linearVelocityY.md).

```csharp
using UnityEngine;

// Ensure that the maximum horizontal speed moving right isn't larger than the configurable value.
public class Example : MonoBehaviour
{
    public float MaximumSpeedRight = 2f;

    private Rigidbody2D rb;

    void Start()
    {
        rb = GetComponent<Rigidbody2D>();
    }

    void FixedUpdate()
    {
        // Clamp the horizontal speed.
        if (rb.linearVelocityX > MaximumSpeedRight)
        {
            rb.linearVelocityX = MaximumSpeedRight;
        }
    }
}
```
