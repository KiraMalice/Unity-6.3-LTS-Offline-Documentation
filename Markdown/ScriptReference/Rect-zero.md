---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rect-zero.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rect-zero.html"
source_sha256: 025cac4e0e5f6c39ad443c1e73605f2381fae8cf13ea129a8ab40d6f0b65a343
---

# [Rect](Rect.md).zero

## Declaration

```csharp
public static Rect zero;
```

### Description

Shorthand for writing `new Rect(0,0,0,0)`.

Additional resources: [Rect](Rect.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Rect initialBox = Rect.zero;
    }
}
```
