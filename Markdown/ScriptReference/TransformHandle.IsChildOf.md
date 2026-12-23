---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle.IsChildOf.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle.IsChildOf.html"
source_sha256: 1fa854e587112e6674a6bd2fb16fb3d835e07bddb9295e0dde1ee5f6221d000b
---

# [TransformHandle](TransformHandle.md).IsChildOf

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

## Declaration

```csharp
public bool IsChildOf(TransformHandle parent);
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
        if (col.transformHandle.IsChildOf(transformHandle))
        {
            return;
        }

        print("Do something here");
    }
}
```
