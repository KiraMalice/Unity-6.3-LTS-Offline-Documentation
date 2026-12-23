---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector4-operator_Vector4.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector4-operator_Vector4.html"
source_sha256: 7aa2e355d20bfd3ee43455ed0580bf19afd02271c5ff056bc7bd4e70d18a06e3
---

# [Vector4](Vector4.md).Vector3

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| v | The Vector4 to convert. |

### Description

Converts a Vector4 to a [Vector3](Vector3.md).

An implicit conversion of a [Vector4](Vector4.md) to a [Vector3](Vector3.md). The [Vector4.w](Vector4-w.md) is discarded.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Create and display a Vector4.
        Vector4 vector4;

        vector4 = new Vector4(1.0f, 2.0f, 3.0f, 4.0f);
        Debug.Log("Vector4: " + vector4);

        // Convert the Vector4 into a Vector3.
        Vector3 vector3;
        vector3 = vector4;

        // The 4.0f is not copied into the Vector3.
        // Show (1.0f, 2.0f, 3.0f).
        Debug.Log("Vector3: " + vector3);
    }
}
```
