---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LineRenderer-maskInteraction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LineRenderer-maskInteraction.html"
source_sha256: 3843b0daeefab9f6a511afc4e60cfcc3bd04ab997f7bd6414bd09106a89f71a8
---

# [LineRenderer](LineRenderer.md).maskInteraction

[Switch to Manual](../Manual/class-LineRenderer.md "Go to LineRenderer Component in the Manual")

## Declaration

```csharp
public SpriteMaskInteraction maskInteraction;
```

### Description

Specifies how the LineRenderer interacts with [SpriteMask](SpriteMask.md).

By default, lines do not interact with SpriteMasks and are visible regardless of whether you assign a SpriteMask or not.
You can make the LineRenderer visible either inside or outside a SpriteMask. To do the former, set this to [SpriteMaskInteraction.VisibleInsideMask](SpriteMaskInteraction.VisibleInsideMask.md). To do the latter, set this to [SpriteMaskInteraction.VisibleOutsideMask](SpriteMaskInteraction.VisibleOutsideMask.md).
Additional resources: [SpriteMaskInteraction](SpriteMaskInteraction.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(LineRenderer))]
public class ExampleClass : MonoBehaviour
{
    private LineRenderer r;
    public SpriteMaskInteraction maskInteraction;

    void Start()
    {
        r = GetComponent<LineRenderer>();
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
