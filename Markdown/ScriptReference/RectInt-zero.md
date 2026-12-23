---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RectInt-zero.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RectInt-zero.html"
source_sha256: 42e831543a50b6b34921ac3a15d43d57ef1097ff3dcaec5b190f0f6525483bc4
---

# [RectInt](RectInt.md).zero

## Declaration

```csharp
public static RectInt zero;
```

### Description

Shorthand for writing `new RectInt(0,0,0,0)`.

Additional resources: [RectInt](RectInt.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        RectInt initialBox = RectInt.zero;
    }
}
```
