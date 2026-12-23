---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics.IgnoreCollision.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics.IgnoreCollision.html"
source_sha256: f9ae754c938a6b59cbf1fc840fedc9106bd72f051534c71bd4e72c73099b8b22
---

# [Physics](Physics.md).IgnoreCollision

## Declaration

```csharp
public static void IgnoreCollision(Collider collider1,
Collider collider2,
bool ignore = true);
```

### Parameters

| Parameter | Description |
| --- | --- |
| collider1 | Any collider. |
| collider2 | Another collider you want to have `collider1` to start or stop ignoring collisions with. |
| ignore | Whether or not the collisions between the two colliders should be ignored or not. |

### Description

Makes the collision detection system ignore all collisions between `collider1` and `collider2`.

This is useful, say, for preventing projectiles from colliding with the object that fires them.  
  
Note that [IgnoreCollision](Physics.IgnoreCollision.md) is not persistent. This means ignore collision state will not be stored in the editor when saving a scene.  
  
If `ignore` is false, collisions can occur. Set `ignore` to true to ignore collisions.  
  
Additional resources: [Physics.IgnoreLayerCollision](Physics.IgnoreLayerCollision.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Transform bulletPrefab;

    void Start()
    {
        Transform bullet = Instantiate(bulletPrefab) as Transform;
        Physics.IgnoreCollision(bullet.GetComponent<Collider>(), GetComponent<Collider>());
    }
}
```
