---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-processorCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-processorCount.html"
source_sha256: ba9168d987a025b850b2e9337b4c36e49db101d00ca3b6317c54f52bd447e183
---

# [SystemInfo](SystemInfo.md).processorCount

## Declaration

```csharp
public static int processorCount;
```

### Description

Number of processors present (Read Only).

Returns the number of "logical processors" (threads) as reported by the operating system.
This is distinct from the number of physical cores. On CPUs with Hyper-Threading or simultaneous multithreading (SMT), a single physical core is split into two logical cores.
For example, a CPU with 4 physical cores and 8 threads will return `8`.
On Android, it reports the number of active processors.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Prints using the following format - "4" on a quad-core CPU.
        print(SystemInfo.processorCount);
    }
}
```

Additional resources: [SystemInfo.processorType](SystemInfo-processorType.md), [SystemInfo.processorFrequency](SystemInfo-processorFrequency.md).
