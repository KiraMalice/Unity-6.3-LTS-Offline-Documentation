---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ReflectionProbe-clearFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ReflectionProbe-clearFlags.html"
source_sha256: 3ea8db7fbb4a57e550c3da0d26a4f1321f850ce0fb516a309875ef2a26071539
---

# [ReflectionProbe](ReflectionProbe.md).clearFlags

[Switch to Manual](../Manual/class-ReflectionProbe.md "Go to ReflectionProbe Component in the Manual")

## Declaration

```csharp
public Rendering.ReflectionProbeClearFlags clearFlags;
```

### Description

How the reflection probe clears the background.

Can be [ReflectionProbeClearFlags.Skybox](Rendering.ReflectionProbeClearFlags.Skybox.md) or [ReflectionProbeClearFlags.SolidColor](Rendering.ReflectionProbeClearFlags.SolidColor.md).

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

Additional resources: [ReflectionProbeClearFlags](Rendering.ReflectionProbeClearFlags.md).
