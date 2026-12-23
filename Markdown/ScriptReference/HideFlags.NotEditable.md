---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HideFlags.NotEditable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HideFlags.NotEditable.html"
source_sha256: 02f8fa95527c55b1863b17f3476932498b7a92a05b4600a6ef543a2cc8f8fe20
---

# [HideFlags](HideFlags.md).NotEditable

## Declaration

```csharp

```

### Description

The object is not editable in the Inspector.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Create a plane and dont let it be modificable in the Inspector
    // nor in the Sceneview.

    void Start()
    {
        GameObject createdGO = GameObject.CreatePrimitive(PrimitiveType.Plane);
        createdGO.hideFlags = HideFlags.NotEditable;
    }
}
```
