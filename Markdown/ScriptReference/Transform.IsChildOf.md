---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform.IsChildOf.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform.IsChildOf.html"
source_sha256: ffbb96f548eaa4ec40defede8a3132474ce35b33452661b48c1406cf3c171ee0
---

# [Transform](Transform.md).IsChildOf

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

## Declaration

```csharp
public bool IsChildOf(Transform parent);
```

### Description

Is this transform a child of `parent`?

Returns a boolean value that indicates whether the transform is a child of a given transform.
true if this transform is a child, deep child (child of a child) or identical to this transform, otherwise false.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void OnTriggerEnter(Collider col)
    {
        // Ignore trigger events if between this collider and colliders in children
        // Eg. when you have a complex character with multiple triggers colliders.
        if (col.transform.IsChildOf(transform))
        {
            return;
        }

        print("Do something here");
    }
}
```
