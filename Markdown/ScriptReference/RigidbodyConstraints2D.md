---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RigidbodyConstraints2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RigidbodyConstraints2D.html"
source_sha256: 99333706c9478b6a408e85f8574dd194ce0b23cea07d1464d5fba20004d3144a
---

# RigidbodyConstraints2D

enumeration

## Declaration

```csharp

```

### Description

Use these flags to constrain motion of a Rigidbody2D.

Common use cases include:

- Freezing rotation for characters that shouldn't rotate when moving, such as in platformers.
- Freezing the X axis for objects that should only move vertically, such as elevators.
- Freezing the Y axis for objects that should only move horizontally, such as platforms that characters jump on.

**Note:** You can combine multiple constraints using the bitwise OR operator (|) to create custom combinations of frozen axes.  
  
Additional resources: [Rigidbody2D.constraints](Rigidbody2D-constraints.md).

```csharp
using UnityEngine;

// This script demonstrates how to freeze the rotation of a Rigidbody2D component
public class Example : MonoBehaviour
{
    private Rigidbody2D rb;

    private void Awake()
    {
        // Fetch the Rigidbody2D component
        rb = GetComponent<Rigidbody2D>();
        // Freeze the rotation of the Rigidbody2D component
        rb.constraints = RigidbodyConstraints2D.FreezeRotation;
    }

    private void Update()
    {
        // If the space key is pressed, add an impulse force to the Rigidbody2D component
        if (Input.GetKeyDown(KeyCode.Space))
        {
            rb.AddForce(Vector2.up * 10, ForceMode2D.Impulse);
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [None](RigidbodyConstraints2D.None.md) | No constraints. |
| [FreezePositionX](RigidbodyConstraints2D.FreezePositionX.md) | Freeze motion along the X-axis. |
| [FreezePositionY](RigidbodyConstraints2D.FreezePositionY.md) | Freeze motion along the Y-axis. |
| [FreezeRotation](RigidbodyConstraints2D.FreezeRotation.md) | Freeze rotation along the Z-axis. |
| [FreezePosition](RigidbodyConstraints2D.FreezePosition.md) | Freeze motion along the X-axis and Y-axis. |
| [FreezeAll](RigidbodyConstraints2D.FreezeAll.md) | Freeze rotation and motion along all axes. |
