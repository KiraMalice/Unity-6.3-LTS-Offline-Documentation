---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Apple.ReplayKit.ReplayKit.APIAvailable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Apple.ReplayKit.ReplayKit.APIAvailable.html"
source_sha256: 52ed59a081ac624b8794ab9108260d038e8d8d214e638fe8c70680b4cc4e88ce
---

**Method group is Obsolete**

# [ReplayKit](Apple.ReplayKit.ReplayKit.md).APIAvailable

## Declaration

```csharp
Obsolete 

public static bool APIAvailable;
```

### Description

A boolean that indicates whether the ReplayKit API is available (where True means available). (Read Only)

Check the value of this property before making other ReplayKit calls. On iOS platforms prior to iOS 9, this property will have a value of false.

```csharp
using System;
using UnityEngine;
#if PLATFORM_IOS
using UnityEngine.iOS;
using UnityEngine.Apple.ReplayKit;

public class Replay : MonoBehaviour
{
    void OnGUI()
    {
        if (!ReplayKit.APIAvailable)
        {
            return;
        }
        // ... ReplayKit calls go here ...
    }
}
#endif
```
