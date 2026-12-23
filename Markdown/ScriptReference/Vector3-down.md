---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3-down.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3-down.html"
source_sha256: 68e8bf65336806261c9db46889ebc269d77d89f0f727fad29900f003285113d0
---

# [Vector3](Vector3.md).down

## Declaration

```csharp
public static Vector3 down;
```

### Description

Shorthand for writing `Vector3(0, -1, 0)`.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        transform.position += Vector3.down * Time.deltaTime;
    }
}
```
