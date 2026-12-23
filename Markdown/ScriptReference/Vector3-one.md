---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3-one.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3-one.html"
source_sha256: 01331cffd934f999ad4c29d6e3f8deba11dfa93551822b8c81055fd30271c48c
---

# [Vector3](Vector3.md).one

## Declaration

```csharp
public static Vector3 one;
```

### Description

Shorthand for writing `Vector3(1, 1, 1)`.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        transform.position = Vector3.one;
    }
}
```
