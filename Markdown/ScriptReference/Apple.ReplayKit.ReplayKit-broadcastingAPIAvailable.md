---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Apple.ReplayKit.ReplayKit-broadcastingAPIAvailable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Apple.ReplayKit.ReplayKit-broadcastingAPIAvailable.html"
source_sha256: a25392fb06b15ff86e245836ebe785235eff5ebf89479b339c82766e861756e3
---

**Method group is Obsolete**

# [ReplayKit](Apple.ReplayKit.ReplayKit.md).broadcastingAPIAvailable

## Declaration

```csharp
Obsolete 

public static bool broadcastingAPIAvailable;
```

### Description

A Boolean that indicates whether ReplayKit broadcasting API is available (true means available) (Read Only).
Check the value of this property before making ReplayKit broadcasting API calls. On iOS versions prior to iOS 10, this property will have a value of false.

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
        if (!ReplayKit.broadcastingAPIAvailable)
        {
            return;
        }
        // ... ReplayKit broadcast calls go here ...
    }
}
#endif
```
