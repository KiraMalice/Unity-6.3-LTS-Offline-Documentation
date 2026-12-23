---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderSettings-fogDensity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderSettings-fogDensity.html"
source_sha256: 636131f1a86d5a991aed90ecf0f873f4662e8c8906c4a9f9d3de8264e7c7eb7c
---

# [RenderSettings](RenderSettings.md).fogDensity

## Declaration

```csharp
public static float fogDensity;
```

### Description

The density of the exponential fog.

Fog density is used by [FogMode.Exponential](FogMode.Exponential.md) and [FogMode.ExponentialSquared](FogMode.ExponentialSquared.md)
modes.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        // Set the fog density
        RenderSettings.fogDensity = 0.1f;

        // And enable fog
        RenderSettings.fog = true;
    }
}
```

Additional resources: [RenderSettings.fogMode](RenderSettings-fogMode.md).
