---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LineRenderer.SetColors.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LineRenderer.SetColors.html"
source_sha256: 5ec2b7392beca569514c5b323bd68f270af5055e19a2014fdff7651f7b77562d
---

**Method group is Obsolete**

# [LineRenderer](LineRenderer.md).SetColors

[Switch to Manual](../Manual/class-LineRenderer.md "Go to LineRenderer Component in the Manual")

## Declaration

```csharp
Obsolete 


public void SetColors(Color start,
Color end);
```

### Description

Set the line color at the start and at the end.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Adds a lineRenderer to this transform and
    // makes the line renderer fade at the end.

    Color c1 = Color.white;
    Color c2 = new Color(1, 1, 1, 0);

    void Start()
    {
        LineRenderer lineRenderer = gameObject.AddComponent<LineRenderer>();
        lineRenderer.material = new Material(Shader.Find("Sprites/Default"));
        lineRenderer.SetColors(c1, c2);
    }
}
```
