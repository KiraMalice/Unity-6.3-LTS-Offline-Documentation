---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderSettings-fog.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderSettings-fog.html"
source_sha256: e604f3dbf301c01d450e9f023c0ef51bb81c0d98ed374a4fbcef7343283bed96
---

# [RenderSettings](RenderSettings.md).fog

## Declaration

```csharp
public static bool fog;
```

### Description

Is fog enabled?

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        // Enable fog
        RenderSettings.fog = true;
    }
}
```

Additional resources: [RenderSettings.fogMode](RenderSettings-fogMode.md).
