---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision-body.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision-body.html"
source_sha256: 2acf5629127ae8ab3ea58d16677b3526669fb1f698e76c29b87f1a05af57cedd
---

# [Collision](Collision.md).body

## Declaration

```csharp
public Component body;
```

### Description

The [Rigidbody](Rigidbody.md) or [ArticulationBody](ArticulationBody.md) of the collider that your [Component](Component.md) collides with (Read Only).

This returns the [Rigidbody](Rigidbody.md) or [ArticulationBody](ArticulationBody.md) of the collider that your [Component](Component.md) collides with. If the collider doesn't have a rigid or articulation body attached, this returns `null`.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    // Print out which type of Component is attached to the collider we hit
    void OnCollisionStay(Collision collision)
    {
        // Check if the collider your GameObject hits has a rigidbody
        if (collision.body as Rigidbody)
        {
            Debug.Log("Has Rigidbody.");
        }

        // Check if the collider your GameObject hits has an articulation body
        if (collision.body as ArticulationBody)
        {
            Debug.Log("Has ArticulationBody.");
        }
    }
}
```
