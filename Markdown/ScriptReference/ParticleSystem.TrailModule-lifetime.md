---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.TrailModule-lifetime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.TrailModule-lifetime.html"
source_sha256: b00b65789375c1d1d45402756fa984c809e4b3a0a2766256ac0d864d376352b2
---

# [ParticleSystem.TrailModule](ParticleSystem.TrailModule.md).lifetime

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.MinMaxCurve lifetime;
```

### Description

The curve describing the trail lifetime, throughout the lifetime of the particle.

This value is relative to the particle lifetime.
Additional resources: [MinMaxCurve](ParticleSystem.MinMaxCurve.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public float hSliderValueLifetime = 1.0f;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var main = ps.main;
        main.startColor = new ParticleSystem.MinMaxGradient(Color.red, Color.yellow);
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
        trails.lifetime = hSliderValueLifetime;
    }

    void OnGUI()
    {
        GUI.Label(new Rect(25, 40, 100, 30), "Lifetime");

        hSliderValueLifetime = GUI.HorizontalSlider(new Rect(95, 45, 100, 30), hSliderValueLifetime, 0.0f, 1.0f);
    }
}
```
