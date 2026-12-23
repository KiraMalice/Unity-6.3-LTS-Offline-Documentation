---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Bounds-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Bounds-ctor.html"
source_sha256: 100e279778ef5a557af1565554d930c9e9d9b73158f28681558615802f7a5fda
---

# Bounds Constructor

## Declaration

```csharp
public Bounds(Vector3 center,
Vector3 size);
```

### Parameters

| Parameter | Description |
| --- | --- |
| center | The location of the origin of the Bounds. |
| size | The dimensions of the Bounds. |

### Description

Creates a new Bounds.

Create a new Bounds with the given center and total size. Bound extents
will be half the given size.

```csharp
// Create bounding box centered at the origin
using UnityEngine;
using System.Collections;

public class Example : MonoBehaviour
{
    Bounds b;

    void Start()
    {
        b = new Bounds(new Vector3(0, 0, 0), new Vector3(1, 2, 1));
    }
}
```

When no parameters are given to the constructor, the bounds created
has a center of (0,0,0) and an extent of (0,0,0).
