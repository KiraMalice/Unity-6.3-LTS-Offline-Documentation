---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TrailRenderer.Clear.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TrailRenderer.Clear.html"
source_sha256: 5dc65911e8cea3dccec5949bb24fc1f996771116760bff3843276fcd61f2eac0
---

# [TrailRenderer](TrailRenderer.md).Clear

[Switch to Manual](../Manual/class-TrailRenderer.md "Go to TrailRenderer Component in the Manual")

## Declaration

```csharp
public void Clear();
```

### Description

Removes all points from the TrailRenderer.
Useful for restarting a trail from a new position.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(TrailRenderer))]
public class ExampleClass : MonoBehaviour
{
    private TrailRenderer tr;

    void Start()
    {
        tr = GetComponent<TrailRenderer>();
        tr.material = new Material(Shader.Find("Sprites/Default"));
    }

    void Update()
    {
        tr.transform.position = new Vector3(Mathf.Sin(Time.time * 1.51f) * 7.0f, Mathf.Cos(Time.time * 1.27f) * 4.0f, 0.0f);
    }

    void OnGUI()
    {
        if (GUI.Button(new Rect(25, 25, 200, 30), "Clear"))
            tr.Clear();
    }
}
```
