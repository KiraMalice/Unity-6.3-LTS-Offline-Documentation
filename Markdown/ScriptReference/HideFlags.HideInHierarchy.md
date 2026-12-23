---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HideFlags.HideInHierarchy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HideFlags.HideInHierarchy.html"
source_sha256: c64830e30f58d154cbdab9e7a5b1f619a9274c5f5251ce3d1e7846f82af1697a
---

# [HideFlags](HideFlags.md).HideInHierarchy

## Declaration

```csharp

```

### Description

The object will not appear in the hierarchy.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Creates 5 planes and hides them from the Hierarchy in the Editor.

    void Start()
    {
        for (int i = 0; i < 5; i++)
        {
            GameObject createdGO = GameObject.CreatePrimitive(PrimitiveType.Plane);
            createdGO.hideFlags = HideFlags.HideInHierarchy;
        }
    }
}
```
