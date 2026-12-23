---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LineRenderer.SetWidth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LineRenderer.SetWidth.html"
source_sha256: 963bf0bbbb2f00732eb80e294119b82899885740210f1fae4115c7ee8ae08e8e
---

**Method group is Obsolete**

# [LineRenderer](LineRenderer.md).SetWidth

[Switch to Manual](../Manual/class-LineRenderer.md "Go to LineRenderer Component in the Manual")

## Declaration

```csharp
Obsolete 


public void SetWidth(float start,
float end);
```

### Parameters

| Parameter | Description |
| --- | --- |
| start | The width at the start of the line. |
| end | The width at the end of the line. |

### Description

Set the line width at the start and at the end.

Additional resources: [startWidth](LineRenderer-startWidth.md), [endWidth](LineRenderer-endWidth.md) or [widthCurve](LineRenderer-widthCurve.md) properties.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Adds a lineRenderer to this transform and
    // Converts the line Renderer into a triangle.

    void Start()
    {
        LineRenderer lineRenderer = gameObject.AddComponent<LineRenderer>();
        lineRenderer.SetWidth(0, 3);
    }
}
```
