---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-isBatchMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-isBatchMode.html"
source_sha256: ce861e5f4042c457b290387407aad471599b2c42e00dc9fdf395ad028a273edc
---

# [Application](Application.md).isBatchMode

## Declaration

```csharp
public static bool isBatchMode;
```

### Description

Returns true when Unity is launched with the **-batchmode** flag from the command line (Read Only).

In batch mode, Unity runs from the command line without user interaction, typically used for automation (builds, tests, CI). For details, refer to [EditorCommandLineArguments](../Manual/EditorCommandLineArguments.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        if (Application.isBatchMode)
        {
            Debug.Log("In BatchMode");
        }
    }
}
```
