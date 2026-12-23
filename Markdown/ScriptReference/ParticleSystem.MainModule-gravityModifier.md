---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MainModule-gravityModifier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MainModule-gravityModifier.html"
source_sha256: c9a2b2f3fb06a694d2e475133df31df99589a9a772e878795ecb02a70964d59f
---

# [ParticleSystem.MainModule](ParticleSystem.MainModule.md).gravityModifier

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.MinMaxCurve gravityModifier;
```

### Description

A scale that this Particle System applies to gravity, defined either by [Physics.gravity](Physics-gravity.md) or [Physics2D.gravity]].

Additional resources: [MinMaxCurve](ParticleSystem.MinMaxCurve.md), [ParticleSystem.MainModule.gravitySource](ParticleSystem.MainModule-gravitySource.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public float hSliderValue = 0.0F;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();
    }

    void Update()
    {
        var main = ps.main;
        main.gravityModifier = hSliderValue;
    }

    void OnGUI()
    {
        hSliderValue = GUI.HorizontalSlider(new Rect(25, 45, 100, 30), hSliderValue, -5.0F, 5.0F);
    }
}
```
