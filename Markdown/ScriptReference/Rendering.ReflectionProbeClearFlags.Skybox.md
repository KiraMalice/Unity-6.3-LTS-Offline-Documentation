---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ReflectionProbeClearFlags.Skybox.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ReflectionProbeClearFlags.Skybox.html"
source_sha256: 2bc340d665d5a3d4b02b7ce4cf2ddbca81d125e3fc1a9910df4231466fcbe8a6
---

# [ReflectionProbeClearFlags](Rendering.ReflectionProbeClearFlags.md).Skybox

## Declaration

```csharp

```

### Description

Clear with the skybox.

If a skybox is not set up, the Reflection Probe will clear with a [ReflectionProbe.backgroundColor](ReflectionProbe-backgroundColor.md).
Additional resources: [ReflectionProbe.clearFlags](ReflectionProbe-clearFlags.md) property.

```csharp
using UnityEngine;
using System.Collections;


public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        ReflectionProbe probe = GetComponent<ReflectionProbe>();

        // Clear with skybox
        probe.clearFlags = UnityEngine.Rendering.ReflectionProbeClearFlags.Skybox;
    }
}
```
