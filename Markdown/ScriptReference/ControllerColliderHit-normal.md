---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ControllerColliderHit-normal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ControllerColliderHit-normal.html"
source_sha256: 19a118525bbf984fffeab3e3ab230ada1f99b9af428a222ba402e524f4e93ac0
---

# [ControllerColliderHit](ControllerColliderHit.md).normal

## Declaration

```csharp
public Vector3 normal;
```

### Description

The normal of the surface we collided with in world space.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void OnControllerColliderHit(ControllerColliderHit hit)
    {
        // print the impact point's normal
        Debug.Log("Normal vector we collided at: " + hit.normal);
    }
}
```

**Note:** When the CharacterController is colliding with an edge or a corner rather than a flat surface,
the reported normal may be different when colliding with BoxColliders than when colliding with MeshColliders.
This is due to a limitation in how PhysX handles Capsule/BoxCollider collisions.
