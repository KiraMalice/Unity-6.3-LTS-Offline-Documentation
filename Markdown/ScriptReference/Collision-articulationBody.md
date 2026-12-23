---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision-articulationBody.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision-articulationBody.html"
source_sha256: 86f2546bb9911e5f90de3983492de720b0fa3f6b1ed72c67c4545c81b31a4859
---

# [Collision](Collision.md).articulationBody

## Declaration

```csharp
public ArticulationBody articulationBody;
```

### Description

The [ArticulationBody](ArticulationBody.md) of the collider that your GameObject collides with (Read Only).

This returns the [ArticulationBody](ArticulationBody.md) of the collider that your GameObject collides with. If the collider doesn't have an articulation body attached, this returns `null`.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    // Make all articulation bodies that your GameObject hits fly upwards
    void OnCollisionStay(Collision collision)
    {
        // Check if the collider your GameObject hits has an articulation body
        // Then apply the force
        if (collision.articulationBody)
        {
            collision.articulationBody.AddForce(Vector3.up * 15);
        }
    }
}
```
