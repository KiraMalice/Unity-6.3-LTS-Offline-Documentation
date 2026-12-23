---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision-thisArticulationBody.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision-thisArticulationBody.html"
source_sha256: 2fdfd5ed99e3063675dcd82f23878ccde1394eac535f3f23abe2c4171fc0a2b8
---

# [Collision](Collision.md).thisArticulationBody

## Declaration

```csharp
public ArticulationBody thisArticulationBody;
```

### Description

The [ArticulationBody](ArticulationBody.md) of the collider of the GameObject which received the [Collision](Collision.md) event (Read Only).

The [ArticulationBody](ArticulationBody.md) of the collider of the GameObject which received the [Collision](Collision.md) event. If there is no articulation body attached, this returns `null`.

````csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
// Make all articulation bodies that your GameObject hits move to the left```
    void OnCollisionStay(Collision collision)
    {
        // Check if the collider your GameObject hits has an articulation body
        // Then apply the force
        if (collision.thisArticulationBody)
        {
            collision.thisArticulationBody.AddForce(Vector3.left * 15);
        }
    }
}
````
