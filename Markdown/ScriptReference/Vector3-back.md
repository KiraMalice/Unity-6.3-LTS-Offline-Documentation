---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3-back.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3-back.html"
source_sha256: 2419f6cc8bcff76983ffb179ff99a340d99328f313e0c4d3deec59406e3ee7d9
---

# [Vector3](Vector3.md).back

## Declaration

```csharp
public static Vector3 back;
```

### Description

Shorthand for writing `Vector3(0, 0, -1)`.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        transform.position += Vector3.back * Time.deltaTime;
    }
}
```
