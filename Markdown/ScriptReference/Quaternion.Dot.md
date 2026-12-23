---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Quaternion.Dot.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Quaternion.Dot.html"
source_sha256: 1afdc2eb7c963a51f033655eaf64e9e243b1dc08ed530ec80e468b9ae45c5460
---

# [Quaternion](Quaternion.md).Dot

[Switch to Manual](../Manual/class-Quaternion.md "Go to Quaternion Component in the Manual")

## Declaration

```csharp
public static float Dot(Quaternion a,
Quaternion b);
```

### Description

The dot product between two rotations.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        print(Quaternion.Dot(transform.rotation, Quaternion.identity));
    }
}
```
