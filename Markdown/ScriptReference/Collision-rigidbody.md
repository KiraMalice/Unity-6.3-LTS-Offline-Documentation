---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision-rigidbody.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision-rigidbody.html"
source_sha256: 64d2a1ff73109e7fcf3d4a17a42b394fb825b5bf4a18e0a48628a9339c2e1f18
---

# [Collision](Collision.md).rigidbody

## Declaration

```csharp
public Rigidbody rigidbody;
```

### Description

The [Rigidbody](Rigidbody.md) we hit (Read Only). This is `null` if the object we hit is a collider with no rigidbody attached.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    // Make all rigidbodies we touch fly upwards
    void OnCollisionStay(Collision collision)
    {
        // Check if the collider we hit has a rigidbody
        // Then apply the force
        if (collision.rigidbody)
        {
            collision.rigidbody.AddForce(Vector3.up * 15);
        }
    }
}
```
