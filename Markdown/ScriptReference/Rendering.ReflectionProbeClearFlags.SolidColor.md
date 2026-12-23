---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ReflectionProbeClearFlags.SolidColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ReflectionProbeClearFlags.SolidColor.html"
source_sha256: 53b4c5329e9880d31fdb84f469c82a7a39821abe16a18bb2f64da52b7d38dfe6
---

# [ReflectionProbeClearFlags](Rendering.ReflectionProbeClearFlags.md).SolidColor

## Declaration

```csharp

```

### Description

Clear with a background color.

Additional resources: [ReflectionProbe.clearFlags](ReflectionProbe-clearFlags.md) property.

```csharp
using UnityEngine;
using System.Collections;


public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        ReflectionProbe probe = GetComponent<ReflectionProbe>();

        // Clear with background color (ignore any skyboxes)
        probe.clearFlags = UnityEngine.Rendering.ReflectionProbeClearFlags.SolidColor;
    }
}
```
