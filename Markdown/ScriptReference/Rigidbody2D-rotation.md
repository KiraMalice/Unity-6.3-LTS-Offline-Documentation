---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D-rotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D-rotation.html"
source_sha256: adff9c9bcbbe3cd380356027f8bc975e388ac2906fa98094f35667e85f08ad9e
---

# [Rigidbody2D](Rigidbody2D.md).rotation

## Declaration

```csharp
public float rotation;
```

### Description

The rotation of the rigidbody.

This is the rotation around the z-axis only.

```csharp
using UnityEngine;

// Rotate rigidBody2D every frame.  Start at 45 degrees.

public class ExampleScript : MonoBehaviour
{
    public Rigidbody2D rigidBody2D;

    void Start()
    {
        rigidBody2D = GetComponent<Rigidbody2D>();
        rigidBody2D.rotation = 45f;
    }

    void FixedUpdate()
    {
        rigidBody2D.rotation += 1.0f;
    }
}
```
