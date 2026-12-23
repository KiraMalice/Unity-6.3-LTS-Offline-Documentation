---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3-right.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3-right.html"
source_sha256: 71e2da58dc80e54af962275ea409f6b06227f6c4f8ce769bf21ba5625ac2955a
---

# [Vector3](Vector3.md).right

## Declaration

```csharp
public static Vector3 right;
```

### Description

Shorthand for writing `Vector3(1, 0, 0)`.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        transform.position += Vector3.right * Time.deltaTime;
    }
}
```
