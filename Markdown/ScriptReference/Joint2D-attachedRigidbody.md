---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Joint2D-attachedRigidbody.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Joint2D-attachedRigidbody.html"
source_sha256: 63ef9e137623a272993583bc39d5913ebf59cf0583ce3217c9f789b9db20087d
---

# [Joint2D](Joint2D.md).attachedRigidbody

## Declaration

```csharp
public Rigidbody2D attachedRigidbody;
```

### Description

The [Rigidbody2D](Rigidbody2D.md) attached to the [Joint2D](Joint2D.md).

[Joint2D](Joint2D.md) are automatically attached to a [Rigidbody2D](Rigidbody2D.md) on the same [GameObject](GameObject.md) as the [Joint2D](Joint2D.md).  
  
Additional resources: [Rigidbody2D](Rigidbody2D.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Vector2 force = Vector2.up;

    void Start()
    {
        // Apply a force to the rigidbody attached to the joint.
        GetComponent<Joint2D>().attachedRigidbody.AddForce(force);
    }
}
```
