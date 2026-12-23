---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TrailRenderer-time.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TrailRenderer-time.html"
source_sha256: 06af49c2d954e7f10b5d087fe7c5cc3c4593ffc7c8afe2ef0bbc08e16ff250dc
---

# [TrailRenderer](TrailRenderer.md).time

[Switch to Manual](../Manual/class-TrailRenderer.md "Go to TrailRenderer Component in the Manual")

## Declaration

```csharp
public float time;
```

### Description

How long does the trail take to fade out.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(TrailRenderer))]
public class ExampleClass : MonoBehaviour
{
    public float time = 1.0f;
    private TrailRenderer tr;

    void Start()
    {
        tr = GetComponent<TrailRenderer>();
        tr.material = new Material(Shader.Find("Sprites/Default"));
    }

    void Update()
    {
        tr.time = time;
        tr.transform.position = new Vector3(Mathf.Sin(Time.time * 1.51f) * 7.0f, Mathf.Cos(Time.time * 1.27f) * 4.0f, 0.0f);
    }

    void OnGUI()
    {
        GUI.Label(new Rect(25, 20, 200, 30), "Time");
        time = GUI.HorizontalSlider(new Rect(125, 25, 200, 30), time, 0.1f, 10.0f);
    }
}
```
