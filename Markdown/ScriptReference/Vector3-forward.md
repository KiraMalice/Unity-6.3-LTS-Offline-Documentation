---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3-forward.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3-forward.html"
source_sha256: 1436e7d7b858aeda18d42dbb0635e7ba1ee11310d31672f1808eedb3e75a02d4
---

# [Vector3](Vector3.md).forward

## Declaration

```csharp
public static Vector3 forward;
```

### Description

Shorthand for writing `Vector3(0, 0, 1)`.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        transform.position += Vector3.forward * Time.deltaTime;
    }
}
```
