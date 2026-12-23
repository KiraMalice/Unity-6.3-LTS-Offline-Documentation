---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDevice-isPresent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDevice-isPresent.html"
source_sha256: 2653151373c51de3f97911cc1a8a1af0b9822da97c0b15511ee0be011b6f5c7d
---

**Removed**

# [XRDevice](XR.XRDevice.md).isPresent

## Declaration

```csharp
Obsolete 

public static bool isPresent;
```

### Description

Successfully detected a XR device in working order.

This property is obsolete and will be removed in an upcoming release.  
  
Instead, find the active XRDisplaySubsystem and check to see if it is running. The example illustrates this process.

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.XR;
internal static class ExampleUtil
{
    public static bool isPresent()
    {
        var xrDisplaySubsystems = new List<XRDisplaySubsystem>();
        SubsystemManager.GetInstances<XRDisplaySubsystem>(xrDisplaySubsystems);
        foreach (var xrDisplay in xrDisplaySubsystems)
        {
            if (xrDisplay.running)
            {
                return true;
            }
        }
        return false;
    }
}
public class CheckXRDisplay : MonoBehaviour
{
    void Awake()
    {
        Debug.Log("Do we have an Active Display? " + ExampleUtil.isPresent().ToString());
    }
}
```
