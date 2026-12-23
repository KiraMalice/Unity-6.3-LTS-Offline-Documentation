---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D-attachedRigidbody.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D-attachedRigidbody.html"
source_sha256: 1476d63396e49f3a232fb3956421b891f15fd73c72c8dacbe83cc65c2cf1f6de
---

# [Collider2D](Collider2D.md).attachedRigidbody

## Declaration

```csharp
public Rigidbody2D attachedRigidbody;
```

### Description

The [Rigidbody2D](Rigidbody2D.md) attached to the [Collider2D](Collider2D.md).

[Collider2D](Collider2D.md) are automatically attached to a [Rigidbody2D](Rigidbody2D.md) on the same [GameObject](GameObject.md) as the [Collider2D](Collider2D.md) or if none is present then on a [Rigidbody2D](Rigidbody2D.md) on the nearest parent [GameObject](GameObject.md). The property will be null if no [Rigidbody2D](Rigidbody2D.md) is attached. In this case, the [Collider2D](Collider2D.md) is attached to a hidden body known as the ground body that lives at the world origin as is set to be [RigidbodyType2D.Static](RigidbodyType2D.Static.md). No reference to this hidden body is available however.  
  
Additional resources: [Rigidbody2D](Rigidbody2D.md), [RigidbodyType2D](RigidbodyType2D.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Vector2 force = Vector2.up;

    void Start()
    {
        // Apply a force to the rigidbody attached to the collider.
        GetComponent<Collider2D>().attachedRigidbody.AddForce(force);
    }
}
```
