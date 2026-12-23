---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TrailRenderer-shadowBias.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TrailRenderer-shadowBias.html"
source_sha256: a92513e852ef368b1cf38e4a8f01905e3ae919fcfaff3a39f2c321959f1d97f7
---

# [TrailRenderer](TrailRenderer.md).shadowBias

[Switch to Manual](../Manual/class-TrailRenderer.md "Go to TrailRenderer Component in the Manual")

## Declaration

```csharp
public float shadowBias;
```

### Description

Apply a shadow bias to prevent self-shadowing artifacts. The specified value is the proportion of the trail width at each segment.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(TrailRenderer))]
public class ExampleClass : MonoBehaviour
{
    private TrailRenderer tr;

    void Start()
    {
        tr = GetComponent<TrailRenderer>();
        tr.material = new Material(Shader.Find("Standard"));
        tr.castShadows = true;
        tr.receiveShadows = true;
        tr.shadowBias = 0.3f;
    }
}
```
