---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-unsupportedIdentifier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-unsupportedIdentifier.html"
source_sha256: 0911ea0557746343415dc9775d3fec23291751cc72a0113eb9a546f3d614dadb
---

# [SystemInfo](SystemInfo.md).unsupportedIdentifier

## Declaration

```csharp
public static string unsupportedIdentifier;
```

### Description

Value returned by SystemInfo string properties which are not supported on the current platform.

```csharp
using UnityEngine;
using System.Collections;

public class NewBehaviourScript : MonoBehaviour
{
    void Start()
    {
        if (SystemInfo.unsupportedIdentifier != SystemInfo.deviceUniqueIdentifier)
        {
            // use SystemInfo.deviceUniqueIdentifier
        }
    }
}
```
