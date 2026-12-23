---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider-attachedArticulationBody.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider-attachedArticulationBody.html"
source_sha256: d4674d204c138ed93dde7ff29b31af95d4f284dc56b90dd0eeb0590c68c0ad6b
---

# [Collider](Collider.md).attachedArticulationBody

## Declaration

```csharp
public ArticulationBody attachedArticulationBody;
```

### Description

The articulation body the collider is attached to.

Returns null if the collider is attached to no articulation body.  
  
 Colliders are automatically connected to the articulation body attached
to the same game object or attached to any parent game object.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Lift the articulation body attached to the collider.
        GetComponent<Collider>().attachedArticulationBody.AddForce(Vector3.up);
    }
}
```
