---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication.Beep.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication.Beep.html"
source_sha256: e1f9ec5e3c25f31d72bd0f57685c5cc918206be8b5364c4e81e412fcb5c8b7c0
---

# [EditorApplication](EditorApplication.md).Beep

## Declaration

```csharp
public static void Beep();
```

### Description

Plays system beep sound.

```csharp
// Play beep sound on menu click

using UnityEditor;
using UnityEngine;

public class BeepExample
{
    [MenuItem("Examples/Play beep")]
    static void DoBeep()
    {
        EditorApplication.Beep();
    }
}
```
