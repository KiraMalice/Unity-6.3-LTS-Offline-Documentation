---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-processorType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-processorType.html"
source_sha256: cff007dcaee30f0a63fe9292e3bc08bf740feb87849f1d45127f283439468b7c
---

# [SystemInfo](SystemInfo.md).processorType

## Declaration

```csharp
public static string processorType;
```

### Description

Processor name (Read Only).

Will return [SystemInfo.unsupportedIdentifier](SystemInfo-unsupportedIdentifier.md) on platforms which don't support this property.

```csharp
using UnityEngine;
using System;
using System.Globalization;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Prints using the following format - "Intel(R) Core(TM)2 Quad CPU Q6600 @ 2.40GHz"
        print(SystemInfo.processorType);

        // Print out the architecture of the running process.
        // We can use the Environment property Is64BitProcess along with SystemInfo.processorType to figure it out.
        // Do a case insensitive string check.
        if (CultureInfo.InvariantCulture.CompareInfo.IndexOf(SystemInfo.processorType, "ARM", CompareOptions.IgnoreCase) >= 0)
        {
            if (Environment.Is64BitProcess)
                Debug.Log("ARM64");
            else
                Debug.Log("ARM");
        }
        else
        {
            // Must be in the x86 family.
            if (Environment.Is64BitProcess)
                Debug.Log("x86_64");
            else
                Debug.Log("x86");
        }
    }
}
```

Additional resources: [SystemInfo.processorCount](SystemInfo-processorCount.md), [SystemInfo.processorFrequency](SystemInfo-processorFrequency.md). On Android prior to 2019.3 this property would return the process architecture rather than the CPU name.
To determine the architecture of the running process see the example code.
