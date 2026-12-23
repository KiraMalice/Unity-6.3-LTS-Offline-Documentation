---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LineRenderer.SetVertexCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LineRenderer.SetVertexCount.html"
source_sha256: 2730f032e08de732d94af9e6e6a7c650528423f3350294c76fc644fdc1becbb2
---

**Method group is Obsolete**

# [LineRenderer](LineRenderer.md).SetVertexCount

[Switch to Manual](../Manual/class-LineRenderer.md "Go to LineRenderer Component in the Manual")

## Declaration

```csharp
Obsolete 


public void SetVertexCount(int count);
```

### Description

Set the number of line segments.

Additional resources: [SetPosition](LineRenderer.SetPosition.md) function.  
  
Additional resources: [SetPositions](LineRenderer.SetPositions.md) function.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Creates a line renderer that follows a Sin() function
    // and animates it.

    Color c1 = Color.yellow;
    Color c2 = Color.red;
    int lengthOfLineRenderer = 20;

    void Start()
    {
        LineRenderer lineRenderer = gameObject.AddComponent<LineRenderer>();
        lineRenderer.material = new Material(Shader.Find("Sprites/Default"));
        lineRenderer.SetColors(c1, c2);
        lineRenderer.SetWidth(0.2f, 0.2f);
        lineRenderer.SetVertexCount(lengthOfLineRenderer);
    }

    void Update()
    {
        LineRenderer lineRenderer = GetComponent<LineRenderer>();
        var points = new Vector3[lengthOfLineRenderer];
        var t = Time.time;
        for (int i = 0; i < lengthOfLineRenderer; i++)
        {
            points[i] = new Vector3(i * 0.5f, Mathf.Sin(i + t), 0);
        }
        lineRenderer.SetPositions(points);
    }
}
```
