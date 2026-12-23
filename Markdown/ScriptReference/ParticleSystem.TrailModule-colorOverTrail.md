---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.TrailModule-colorOverTrail.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.TrailModule-colorOverTrail.html"
source_sha256: 92a2a5f2810cf1368b1b2b9b50f73e763ddc83f4a1aeed95561dc8c8fc7b3a4d
---

# [ParticleSystem.TrailModule](ParticleSystem.TrailModule.md).colorOverTrail

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.MinMaxGradient colorOverTrail;
```

### Description

The gradient that controls the trail colors over the length of the trail.

Additional resources: [MinMaxGradient](ParticleSystem.MinMaxGradient.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    private Gradient gradient = new Gradient();
    public bool swapColors = true;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var main = ps.main;
        main.startSize = 0.1f;
        main.startLifetime = 1.5f;

        var trails = ps.trails;
        trails.enabled = true;

        var psr = GetComponent<ParticleSystemRenderer>();
        psr.trailMaterial = new Material(Shader.Find("Sprites/Default"));
    }

    void Update()
    {
        var trails = ps.trails;
        if (swapColors)
        {
            gradient.SetKeys(
                new GradientColorKey[] { new GradientColorKey(Color.blue, 0.0f), new GradientColorKey(Color.green, 1.0f) },
                new GradientAlphaKey[] { new GradientAlphaKey(1.0f, 0.0f), new GradientAlphaKey(1.0f, 1.0f) }
            );
        }
        else
        {
            gradient.SetKeys(
                new GradientColorKey[] { new GradientColorKey(Color.green, 0.0f), new GradientColorKey(Color.blue, 1.0f) },
                new GradientAlphaKey[] { new GradientAlphaKey(1.0f, 0.0f), new GradientAlphaKey(1.0f, 1.0f) }
            );
        }

        trails.colorOverTrail = gradient;
    }

    void OnGUI()
    {
        swapColors = GUI.Toggle(new Rect(25, 25, 200, 30), swapColors, "Swap Trail Colors");
    }
}
```
