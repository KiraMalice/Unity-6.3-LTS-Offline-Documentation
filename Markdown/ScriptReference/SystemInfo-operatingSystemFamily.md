---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-operatingSystemFamily.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-operatingSystemFamily.html"
source_sha256: c0526031e118c05a2a595940708bf49833c3047177bea481ff76a99bcc52f138
---

# [SystemInfo](SystemInfo.md).operatingSystemFamily

## Declaration

```csharp
public static OperatingSystemFamily operatingSystemFamily;
```

### Description

Returns the operating system family the game is running on (Read Only).

This API is used by UI code to distinguish between desktop OS families with different UI conventions. For all non-desktop platforms it will currently return [OperatingSystemFamily.Other](OperatingSystemFamily.Other.md).

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        if (SystemInfo.operatingSystemFamily == OperatingSystemFamily.MacOSX)
            Debug.Log("Do something special here");
    }
}
```

Additional resources: [OperatingSystemFamily](OperatingSystemFamily.md) enum, [SystemInfo](SystemInfo.md) class.
