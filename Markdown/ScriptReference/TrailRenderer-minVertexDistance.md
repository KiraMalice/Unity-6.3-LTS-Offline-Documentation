---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TrailRenderer-minVertexDistance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TrailRenderer-minVertexDistance.html"
source_sha256: 38c495f397782e9011fc374207c38a5855d28a52ee7f9d9b4ea03e0bdaf7d3f3
---

# [TrailRenderer](TrailRenderer.md).minVertexDistance

[Switch to Manual](../Manual/class-TrailRenderer.md "Go to TrailRenderer Component in the Manual")

## Declaration

```csharp
public float minVertexDistance;
```

### Description

Set the minimum distance the trail can travel before a new vertex is added to it.

Smaller values with give smoother trails, consisting of more vertices, but costing more performance.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(TrailRenderer))]
public class ExampleClass : MonoBehaviour
{
    public float minVertexDistance = 0.5f;
    private TrailRenderer tr;

    void Start()
    {
        tr = GetComponent<TrailRenderer>();
        tr.material = new Material(Shader.Find("Sprites/Default"));
    }

    void Update()
    {
        tr.minVertexDistance = minVertexDistance;
        tr.transform.position = new Vector3(Mathf.Sin(Time.time * 1.51f) * 7.0f, Mathf.Cos(Time.time * 1.27f) * 4.0f, 0.0f);
    }

    void OnGUI()
    {
        GUI.Label(new Rect(25, 20, 200, 30), "Vertex Distance");
        minVertexDistance = GUI.HorizontalSlider(new Rect(165, 25, 200, 30), minVertexDistance, 0.1f, 5.0f);
    }
}
```
