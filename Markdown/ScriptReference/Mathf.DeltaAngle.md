---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.DeltaAngle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.DeltaAngle.html"
source_sha256: 662622abd641a5ff6edbd346d34fab488bd1feb30b481c07174670b88881cfb2
---

# [Mathf](Mathf.md).DeltaAngle

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static float DeltaAngle(float current,
float target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| current | The current angle in degrees. |
| target | The target angle in degrees. |

### Returns

**float**
A value between -180 (exclusive) and 180 (inclusive) in degrees

### Description

Calculates the shortest difference between two angles.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Prints 90
        Debug.Log(Mathf.DeltaAngle(1080, 90));
    }
}
```
