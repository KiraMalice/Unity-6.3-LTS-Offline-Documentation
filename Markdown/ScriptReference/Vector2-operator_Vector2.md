---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2-operator_Vector2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2-operator_Vector2.html"
source_sha256: a33671d98285370ec970d2d155568a05f1fd7d88505a3b68cbd5a2ba6a6ce418
---

# [Vector2](Vector2.md).Vector3

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| v | The Vector2 to convert. |

### Description

Converts a [Vector2](Vector2.md) to a [Vector3](Vector3.md).

A [Vector2](Vector2.md) can be implicitly converted into a [Vector3](Vector3.md). (The z is set to zero in the result).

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
