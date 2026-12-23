---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision-thisTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision-thisTransform.html"
source_sha256: f555a964babc9a68fb997588ee08522ebd9594f1a591e0f1234824a0dcf8ed92
---

# [Collision](Collision.md).thisTransform

## Declaration

```csharp
public Transform thisTransform;
```

### Description

The [Transform](Transform.md) of the [GameObject](GameObject.md) that received the [Collision](Collision.md) event (Read Only).

If a [Rigidbody](Rigidbody.md) was attached to the [Collider](Collider.md) that belongs to the [GameObject](GameObject.md) that received the [Collision](Collision.md) event, the transform is the transform attached to the [Rigidbody](Rigidbody.md).
If a [Rigidbody](Rigidbody.md) was not attached to the [Collider](Collider.md) that belongs to the [GameObject](GameObject.md) that received the collision event, the transform will be the transform attached to the collider.

```csharp
// Attach this script to a GameObject with a Collider and Rigidbody.
// Make sure the object you’re colliding with also has a Collider (and optionally a Rigidbody).

using UnityEngine;

public class CollisionLogger : MonoBehaviour
{
    private void OnCollisionEnter(Collision collision)
    {
        Transform ourTransform = collision.thisTransform;

        // Log the position, rotation, and scale of the hit object
        Debug.Log("Collision Event On: " + ourTransform.name);
        Debug.Log("Position: " + ourTransform.position);
        Debug.Log("Rotation: " + ourTransform.rotation);
        Debug.Log("Scale: " + ourTransform.localScale);
    }
}
```
