---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider-material.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider-material.html"
source_sha256: 5e9ac626e1734a529860e10e6a06c285f74b928957dd4a3887d185805c6ddfd9
---

# [Collider](Collider.md).material

## Declaration

```csharp
public PhysicsMaterial material;
```

### Description

The material used by the collider.

If material is shared by colliders,
it will duplicate the material and assign it to the collider.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Expose properties in the inspector for easy adjustment.
    float dynFriction;
    float statFriction;

    Collider coll;

    void Start()
    {
        coll = GetComponent<Collider>();

        coll.material.dynamicFriction = dynFriction;
        coll.material.staticFriction = statFriction;
    }
}
```
