---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LineRenderer.SetPositions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LineRenderer.SetPositions.html"
source_sha256: 8fca1d25943213b927de358fcaadad68fa3bc3b3f7dfe40cc273dfb1a00217aa
---

# [LineRenderer](LineRenderer.md).SetPositions

[Switch to Manual](../Manual/class-LineRenderer.md "Go to LineRenderer Component in the Manual")

## Declaration

```csharp
public void SetPositions(Vector3[] positions);
```

## Declaration

```csharp
public void SetPositions(NativeArray<Vector3> positions);
```

## Declaration

```csharp
public void SetPositions(NativeSlice<Vector3> positions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| positions | The array of positions to set. |

### Description

Set the positions of all vertices in the line.

This method is preferred to [SetPosition](LineRenderer.SetPosition.md) when setting all positions, as it is more efficient to set all positions using a single command than to set each position individually. Note that [positionCount](LineRenderer-positionCount.md) must be called before [SetPositions](LineRenderer.SetPositions.md). Also [SetPositions](LineRenderer.SetPositions.md) ignores points with indices beyond [positionCount](LineRenderer-positionCount.md).  
  
Additional resources: [positionCount](LineRenderer-positionCount.md) property, [SetPosition](LineRenderer.SetPosition.md) function.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    // Creates a line renderer that follows a Sin() function
    // and animates it.

    public Color c1 = Color.yellow;
    public Color c2 = Color.red;
    public int lengthOfLineRenderer = 20;

    LineRenderer lineRenderer;

    void Start()
    {
        lineRenderer = gameObject.AddComponent<LineRenderer>();
        lineRenderer.material = new Material(Shader.Find("Sprites/Default"));
        lineRenderer.widthMultiplier = 0.2f;
        lineRenderer.positionCount = lengthOfLineRenderer;

        // A simple 2 color gradient with a fixed alpha of 1.0f.
        float alpha = 1.0f;
        Gradient gradient = new Gradient();
        gradient.SetKeys(
            new GradientColorKey[] { new GradientColorKey(c1, 0.0f), new GradientColorKey(c2, 1.0f) },
            new GradientAlphaKey[] { new GradientAlphaKey(alpha, 0.0f), new GradientAlphaKey(alpha, 1.0f) }
        );
        lineRenderer.colorGradient = gradient;
    }

    void Update()
    {
        LineRenderer lineRenderer = GetComponent<LineRenderer>();
        var points = new Vector3[lengthOfLineRenderer];
        var t = Time.time;
        for (int i = 0; i < lengthOfLineRenderer; i++)
        {
            points[i] = new Vector3(i * 0.5f, Mathf.Sin(i + t), 0.0f);
        }
        lineRenderer.SetPositions(points);
    }
}
```
