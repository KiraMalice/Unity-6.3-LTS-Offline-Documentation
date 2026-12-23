---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Debug.Break.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Debug.Break.html"
source_sha256: 6b18424c7595674cbc722144c6fc48b3804aa4a69fe8071351982a000c93760e
---

# [Debug](Debug.md).Break

[Switch to Manual](../Manual/class-Debug.md "Go to Debug Component in the Manual")

## Declaration

```csharp
public static void Break();
```

### Description

Pauses the editor.

This is useful when you want to check certain values on the
inspector and you are not able to pause it manually.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        Debug.Break();
    }
}
```
