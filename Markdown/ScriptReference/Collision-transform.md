---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision-transform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision-transform.html"
source_sha256: bd1e1fb77d42d92f01d8aba1f926893900dad2627e4943987e486e21bdd3a1c0
---

# [Collision](Collision.md).transform

## Declaration

```csharp
public Transform transform;
```

### Description

The [Transform](Transform.md) of the object we hit (Read Only).

If we collided against a collider with a [Rigidbody](Rigidbody.md), the transform will be the transform attached to the rigidbody.
If we collided against a collider without a rigidbody, the transform will be the transform attached to the collider.

```csharp
// Attach this script to a GameObject with a Collider and Rigidbody.
// Make sure the object you’re colliding with also has a Collider (and optionally a Rigidbody).

using UnityEngine;

public class CollisionLogger : MonoBehaviour
{
    private void OnCollisionEnter(Collision collision)
    {
        // Get the transform of the object we collided with
        Transform hitTransform = collision.transform;

        // Log the position, rotation, and scale of the hit object
        Debug.Log("Collided with: " + hitTransform.name);
        Debug.Log("Position: " + hitTransform.position);
        Debug.Log("Rotation: " + hitTransform.rotation);
        Debug.Log("Scale: " + hitTransform.localScale);
    }
}
```
