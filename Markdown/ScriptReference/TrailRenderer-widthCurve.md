---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TrailRenderer-widthCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TrailRenderer-widthCurve.html"
source_sha256: 5c56fba7346c02557ef4769bc26f7d0d61f153799bc27594e5d043e5bc980483
---

# [TrailRenderer](TrailRenderer.md).widthCurve

[Switch to Manual](../Manual/class-TrailRenderer.md "Go to TrailRenderer Component in the Manual")

## Declaration

```csharp
public AnimationCurve widthCurve;
```

### Description

Set the curve describing the width of the trail at various points along its length.

This property is multiplied by [TrailRenderer.widthMultiplier](TrailRenderer-widthMultiplier.md) to get the final width of the trail.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(TrailRenderer))]
public class ExampleClass : MonoBehaviour
{
    public float width = 1.0f;
    public bool useCurve = true;
    private TrailRenderer tr;

    void Start()
    {
        tr = GetComponent<TrailRenderer>();
        tr.material = new Material(Shader.Find("Sprites/Default"));
    }

    void Update()
    {
        AnimationCurve curve = new AnimationCurve();
        if (useCurve)
        {
            curve.AddKey(0.0f, 0.0f);
            curve.AddKey(1.0f, 1.0f);
        }
        else
        {
            curve.AddKey(0.0f, 1.0f);
            curve.AddKey(1.0f, 1.0f);
        }

        tr.widthCurve = curve;
        tr.widthMultiplier = width;
        tr.transform.position = new Vector3(Mathf.Sin(Time.time * 1.51f) * 7.0f, Mathf.Cos(Time.time * 1.27f) * 4.0f, 0.0f);
    }

    void OnGUI()
    {
        GUI.Label(new Rect(25, 20, 200, 30), "Width");
        width = GUI.HorizontalSlider(new Rect(125, 25, 200, 30), width, 0.1f, 1.0f);
        useCurve = GUI.Toggle(new Rect(25, 65, 200, 30), useCurve, "Use Curve");
    }
}
```
