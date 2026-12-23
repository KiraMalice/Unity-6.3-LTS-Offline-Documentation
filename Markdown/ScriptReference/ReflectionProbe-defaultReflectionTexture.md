---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ReflectionProbe-defaultReflectionTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ReflectionProbe-defaultReflectionTexture.html"
source_sha256: 6fe63b12a34990b63885693540f3bcd8295266267ecfe593f24e631da13469b4
---

# [ReflectionProbe](ReflectionProbe.md).defaultReflectionTexture

[Switch to Manual](../Manual/class-ReflectionProbe.md "Go to ReflectionProbe Component in the Manual")

## Declaration

```csharp

```

### Description

Adds a delegate to get notifications when the default specular Cubemap is changed.

Additional resources: [ReflectionProbe](ReflectionProbe.md).

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class ReflectionProbeManager : MonoBehaviour
{
    private static void OnSetDefaultReflection(Texture cubemap)
    {
        Debug.Log("Default reflection cubemap was changed.");
    }

    void Start()
    {
        ReflectionProbe.defaultReflectionTexture += OnSetDefaultReflection;
    }

    void OnDestroy()
    {
        ReflectionProbe.defaultReflectionTexture -= OnSetDefaultReflection;
    }
}
```
