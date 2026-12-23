---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform-root.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform-root.html"
source_sha256: 89927488be25ef3fa38423c0596250d504b6d2e3706bd24ca5759bcc33f1082e
---

# [Transform](Transform.md).root

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

## Declaration

```csharp
public Transform root;
```

### Description

Returns the topmost transform in the hierarchy.

(This never returns null, if this Transform doesn't have a parent it returns itself.)

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Is a collision between two objects with different roots?
    void OnCollisionEnter(Collision collision)
    {
        if (collision.transform.root != transform.root)
        {
            print("The colliding objects are not in the same hierarchy");
        }
    }
}
```
