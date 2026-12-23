---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.TrailModule-lifetimeMultiplier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.TrailModule-lifetimeMultiplier.html"
source_sha256: 11c0d0b1b1988dafbd6d03fea082e8be1d323b66c37b416346d6f28b49a13446
---

# [ParticleSystem.TrailModule](ParticleSystem.TrailModule.md).lifetimeMultiplier

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float lifetimeMultiplier;
```

### Description

A multiplier for [ParticleSystem.TrailModule.lifetime](ParticleSystem.TrailModule-lifetime.md).

This is more efficient than accessing the whole curve, if you only want to change the overall lifetime multiplier.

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
        trails.lifetimeMultiplier = hSliderValueLifetime;
    }

    void OnGUI()
    {
        GUI.Label(new Rect(25, 40, 100, 30), "Lifetime");

        hSliderValueLifetime = GUI.HorizontalSlider(new Rect(95, 45, 100, 30), hSliderValueLifetime, 0.0f, 1.0f);
    }
}
```
