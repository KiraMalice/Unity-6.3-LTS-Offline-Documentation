---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3-zero.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3-zero.html"
source_sha256: e08b13b151ddae173b042a7402d4a16914f845a2c210a9f462cce7cc2a571904
---

# [Vector3](Vector3.md).zero

## Declaration

```csharp
public static Vector3 zero;
```

### Description

Shorthand for writing `Vector3(0, 0, 0)`.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        transform.position = Vector3.zero;
    }
}
```
