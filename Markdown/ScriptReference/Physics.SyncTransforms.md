---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics.SyncTransforms.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics.SyncTransforms.html"
source_sha256: f70c47ccfdeac028506019096bec1aa56c91818169551ff6332b5967b11932b6
---

# [Physics](Physics.md).SyncTransforms

## Declaration

```csharp
public static void SyncTransforms();
```

### Description

Apply Transform changes to the physics engine.

When a [Transform](Transform.md) component changes, any [Rigidbody](Rigidbody.md) or [Collider](Collider.md) on that [Transform](Transform.md) or its children may need to be repositioned, rotated or scaled depending on the change to the [Transform](Transform.md). Use this function to flush those changes to the physics engine manually.  
  
 Appropriate usage scenarios:
\* Don’t use it in FixedUpdate() — Unity already syncs transforms automatically before each physics step.
\* Do use it after Transform changes in Update()/LateUpdate() if you’re immediately performing a physics query.
\* Don’t overuse it — it’s expensive if called every frame unnecessarily.

```csharp
using UnityEngine;

public class SyncTransformExample : MonoBehaviour
{
    public Transform target;

    void Update()
    {
        // 1. Move a target object by setting its transform.position directly.
        target.position = new Vector3(5, 0, 0);

        // 2. Immediately tell Unity's physics engine to update its internal representation
        //    of all transforms (including the one just moved).
        Physics.SyncTransforms();

        // 3. Run a physics query — in this case, check if a sphere with radius 0.5
        //    centered at the new target position overlaps any colliders.
        if (Physics.CheckSphere(target.position, 0.5f))
        {
            Debug.Log("Something is overlapping the moved object!");
        }
    }
}
```
