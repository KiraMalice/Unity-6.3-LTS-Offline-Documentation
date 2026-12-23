---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D-linearVelocityY.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D-linearVelocityY.html"
source_sha256: 4278e0baa1d23233b504865154c830b212d42e7bce15617d4a20b6389a41261d
---

# [Rigidbody2D](Rigidbody2D.md).linearVelocityY

## Declaration

```csharp
public float linearVelocityY;
```

### Description

The Y component of the linear velocity of the Rigidbody2D in world-units per second.

The linear velocity is specified as a [Vector2](Vector2.md) with components in the X and Y directions (there is no Z direction in 2D physics).  
  
This property lets you read or write the Y component of the [Rigidbody2D.linearVelocity](Rigidbody2D-linearVelocity.md) separately without affecting the X component of the [Rigidbody2D.linearVelocity](Rigidbody2D-linearVelocity.md). This can be convenient when dealing with only X or Y directions in isolation.  
  
Additional resources: [Rigidbody2D.linearVelocity](Rigidbody2D-linearVelocity.md) and [Rigidbody2D.linearVelocityX](Rigidbody2D-linearVelocityX.md).

```csharp
using UnityEngine;

// Ensure that the maximum vertical speed moving up isn't larger than the configurable value.
public class Example : MonoBehaviour
{
    public float MaximumVerticalSpeed = 2f;

    private Rigidbody2D rb;

    void Start()
    {
        rb = GetComponent<Rigidbody2D>();
    }

    void FixedUpdate()
    {
        // Clamp the vertical speed.
        if (rb.linearVelocityY > MaximumVerticalSpeed)
        {
            rb.linearVelocityY = MaximumVerticalSpeed;
        }
    }
}
```
