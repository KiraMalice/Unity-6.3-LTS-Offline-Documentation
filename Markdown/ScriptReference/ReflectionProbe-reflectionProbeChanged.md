---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ReflectionProbe-reflectionProbeChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ReflectionProbe-reflectionProbeChanged.html"
source_sha256: 805192981757d6ca3b9e6322e13c5447c8a78801adff3ecc038445a228374978
---

# [ReflectionProbe](ReflectionProbe.md).reflectionProbeChanged

[Switch to Manual](../Manual/class-ReflectionProbe.md "Go to ReflectionProbe Component in the Manual")

## Declaration

```csharp

```

### Description

Adds a delegate to get notifications when a Reflection Probe is added to a Scene or removed from a Scene.

Additional resources: [ReflectionProbe](ReflectionProbe.md), [ReflectionProbeEvent](ReflectionProbe.ReflectionProbeEvent.md).

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class ReflectionProbeManager : MonoBehaviour
{
    private static void OnReflectionProbeEvent(ReflectionProbe probe, ReflectionProbe.ReflectionProbeEvent eventType)
    {
        Debug.Log("A ReflectionProbe event has occured: " + eventType);
    }

    void Start()
    {
        ReflectionProbe.reflectionProbeChanged += OnReflectionProbeEvent;
    }

    void OnDestroy()
    {
        ReflectionProbe.reflectionProbeChanged -= OnReflectionProbeEvent;
    }
}
```
