---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider-attachedRigidbody.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider-attachedRigidbody.html"
source_sha256: 3e90824f6601702104e22a28e09e9d3faf9d40f846f38f982c20ed21bfd88a3c
---

# [Collider](Collider.md).attachedRigidbody

## Declaration

```csharp
public Rigidbody attachedRigidbody;
```

### Description

The rigidbody the collider is attached to.

Returns null if the collider is attached to no rigidbody.  
  
Colliders are automatically connected to the rigidbody attached
to the same game object or attached to any parent game object.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Lift the rigidbody attached to the collider.
        GetComponent<Collider>().attachedRigidbody.AddForce(0, 1, 0);
    }
}
```
