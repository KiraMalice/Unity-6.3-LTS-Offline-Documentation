---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2-operator_Vector3.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2-operator_Vector3.html"
source_sha256: d195e10af54c4b8381726db559de1f1674e302f25038bc9759b82b477ab99929
---

# [Vector2](Vector2.md).Vector2

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| v | The input [Vector3](Vector3.md) value to convert to a [Vector2](Vector2.md). |

### Returns

**Vector2**
A [Vector2](Vector2.md) initialized with components `v.x` and `v.y`.

### Description

Converts a [Vector3](Vector3.md) to a [Vector2](Vector2.md).

An implicit conversion operator that converts an input [Vector3](Vector3.md) value to a [Vector2](Vector2.md). The [Vector3.x](Vector3-x.md) and [Vector3.y](Vector3-y.md) components are used to initialize the result and the [Vector3.z](Vector3-z.md) component is discarded.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        Vector2 v2 = new Vector2(1, 2);
        Debug.Log("Vector2 is: " + v2);

        // convert v2 to v3
        Vector3 v3 = v2;
        Debug.Log("Vector3 is: " + v3);

        // convert v3 to new Vector3
        Debug.Log("Set v3 to (3, 4, 5)");
        v3 = new Vector3(3, 4, 5);

        // convert v3 to v2
        v2 = v3;
        Debug.Log("Vector2 is: " + v2);
    }
}
```
