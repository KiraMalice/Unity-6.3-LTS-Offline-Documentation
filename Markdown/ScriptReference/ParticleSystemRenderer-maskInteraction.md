---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemRenderer-maskInteraction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemRenderer-maskInteraction.html"
source_sha256: 3d98aca6e2447440cffe695f1d51b397a2439e5d345658519f4329248e274d64
---

# [ParticleSystemRenderer](ParticleSystemRenderer.md).maskInteraction

## Declaration

```csharp
public SpriteMaskInteraction maskInteraction;
```

### Description

Specifies how the Particle System Renderer interacts with [SpriteMask](SpriteMask.md).

By default, particles do not interact with SpriteMasks and are visible regardless of whether you assign a SpriteMask or not.
You can make the ParticleSystemRenderer visible either inside or outside a SpriteMask. To do the former, set this to [SpriteMaskInteraction.VisibleInsideMask](SpriteMaskInteraction.VisibleInsideMask.md). To do the latter, set this to [SpriteMaskInteraction.VisibleOutsideMask](SpriteMaskInteraction.VisibleOutsideMask.md).
Additional resources: [SpriteMaskInteraction](SpriteMaskInteraction.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystemRenderer psr;
    public SpriteMaskInteraction maskInteraction;

    void Start()
    {
        psr = GetComponent<ParticleSystemRenderer>();
    }

    void Update()
    {
        psr.maskInteraction = maskInteraction;
    }

    void OnGUI()
    {
        maskInteraction = (SpriteMaskInteraction)GUI.SelectionGrid(new Rect(25, 25, 900, 30), (int)maskInteraction, new GUIContent[] { new GUIContent("No Masking"), new GUIContent("Visible Inside Mask"), new GUIContent("Visible Outside Mask") }, 3);
    }
}
```
