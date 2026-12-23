---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.TrailModule-attachRibbonsToTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.TrailModule-attachRibbonsToTransform.html"
source_sha256: 6d2a4aea022e796fd2def778633f20a8b27651a42d6bc2e1e2b158fc5fed14d9
---

# [ParticleSystem.TrailModule](ParticleSystem.TrailModule.md).attachRibbonsToTransform

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public bool attachRibbonsToTransform;
```

### Description

Adds an extra position to each ribbon, connecting it to the location of the Transform Component.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public bool attachRibbonsToTransform = true;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var main = ps.main;
        main.startColor = new ParticleSystem.MinMaxGradient(Color.red, Color.yellow);
        main.startSize = new ParticleSystem.MinMaxCurve(0.01f, 1.0f);
        main.startLifetime = 1.5f;

        var shape = ps.shape;
        shape.radius = 2.0f;
        shape.radiusThickness = 0.0f;

        var trails = ps.trails;
        trails.enabled = true;
        trails.mode = ParticleSystemTrailMode.Ribbon;

        var psr = GetComponent<ParticleSystemRenderer>();
        psr.trailMaterial = new Material(Shader.Find("Sprites/Default"));
    }

    void Update()
    {
        var trails = ps.trails;
        trails.attachRibbonsToTransform = attachRibbonsToTransform;
    }

    void OnGUI()
    {
        attachRibbonsToTransform = GUI.Toggle(new Rect(25, 25, 200, 30), attachRibbonsToTransform, "Attach Ribbons To Transform");
    }
}
```
