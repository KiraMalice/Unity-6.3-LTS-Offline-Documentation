---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.TrailModule-shadowBias.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.TrailModule-shadowBias.html"
source_sha256: 696919400dff7ad650ef95c5b1f57d15dcc546267c6cd53d4618fe4ad1ca61df
---

# [ParticleSystem.TrailModule](ParticleSystem.TrailModule.md).shadowBias

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float shadowBias;
```

### Description

Apply a shadow bias to prevent self-shadowing artifacts. The specified value is the proportion of the trail width at each segment.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public float hSliderValueBias = 1.0f;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var main = ps.main;
        main.startColor = new ParticleSystem.MinMaxGradient(Color.red, Color.yellow);
        main.startSize = 0.1f;

        var trails = ps.trails;
        trails.enabled = true;

        var psr = GetComponent<ParticleSystemRenderer>();
        psr.trailMaterial = new Material(Shader.Find("Sprites/Default"));
    }

    void Update()
    {
        var trails = ps.trails;
        trails.shadowBias = hSliderValueBias;
    }

    void OnGUI()
    {
        GUI.Label(new Rect(25, 40, 100, 30), "Shadow Bias");

        hSliderValueBias = GUI.HorizontalSlider(new Rect(55, 45, 100, 30), hSliderValueBias, 0.0f, 1.0f);
    }
}
```
