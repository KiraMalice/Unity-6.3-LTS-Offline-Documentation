---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TrailRenderer-maskInteraction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TrailRenderer-maskInteraction.html"
source_sha256: d44a306c4c224981ebe2b3a8e41fc4da2e50b0cbb42ab73b9d26ae090e65562a
---

# [TrailRenderer](TrailRenderer.md).maskInteraction

[Switch to Manual](../Manual/class-TrailRenderer.md "Go to TrailRenderer Component in the Manual")

## Declaration

```csharp
public SpriteMaskInteraction maskInteraction;
```

### Description

Specifies how the TrailRenderer interacts with [SpriteMask](SpriteMask.md).

By default, trails do not interact with SpriteMasks and are visible regardless of whether you assign a SpriteMask or not.
You can make the TrailRenderer visible either inside or outside a SpriteMask. To do the former, set this to [SpriteMaskInteraction.VisibleInsideMask](SpriteMaskInteraction.VisibleInsideMask.md). To do the latter, set this to [SpriteMaskInteraction.VisibleOutsideMask](SpriteMaskInteraction.VisibleOutsideMask.md).
Additional resources: [SpriteMaskInteraction](SpriteMaskInteraction.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(TrailRenderer))]
public class ExampleClass : MonoBehaviour
{
    private TrailRenderer r;
    public SpriteMaskInteraction maskInteraction;

    void Start()
    {
        r = GetComponent<TrailRenderer>();
    }

    void Update()
    {
        r.maskInteraction = maskInteraction;
    }

    void OnGUI()
    {
        maskInteraction = (SpriteMaskInteraction)GUI.SelectionGrid(new Rect(25, 25, 900, 30), (int)maskInteraction, new GUIContent[] { new GUIContent("No Masking"), new GUIContent("Visible Inside Mask"), new GUIContent("Visible Outside Mask") }, 3);
    }
}
```
