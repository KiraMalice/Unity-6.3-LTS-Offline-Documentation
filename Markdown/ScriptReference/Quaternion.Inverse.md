---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Quaternion.Inverse.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Quaternion.Inverse.html"
source_sha256: fbf0b867ffea54994080a1549d7ae482a4bed6c91509b3c675a77878e4b35455
---

# [Quaternion](Quaternion.md).Inverse

[Switch to Manual](../Manual/class-Quaternion.md "Go to Quaternion Component in the Manual")

## Declaration

```csharp
public static Quaternion Inverse(Quaternion rotation);
```

### Description

Returns the Inverse of `rotation`.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Sets this transform to have the opposite rotation of the target

    Transform target;
    void Update()
    {
        transform.rotation = Quaternion.Inverse(target.rotation);
    }
}
```
