---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.NoiseModule-octaveMultiplier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.NoiseModule-octaveMultiplier.html"
source_sha256: ac20bf6786e73d5014e5a655020078e868686bf83d7b7a394adc808d851489e0
---

# [ParticleSystem.NoiseModule](ParticleSystem.NoiseModule.md).octaveMultiplier

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float octaveMultiplier;
```

### Description

When combining each octave, scale the intensity by this amount.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public float hSliderValueOctaves = 1.0f;
    public float hSliderValueOctaveMultiplier = 0.5f;
    public float hSliderValueOctaveScale = 2.0f;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var noise = ps.noise;
        noise.enabled = true;

        // Set color by speed, to demonstrate the effects of the Noise Module
        var colorBySpeed = ps.colorBySpeed;
        colorBySpeed.enabled = true;

        Gradient gradient = new Gradient();
        gradient.SetKeys(
            new GradientColorKey[] { new GradientColorKey(Color.green, 0.0f), new GradientColorKey(Color.red, 1.0f) },
            new GradientAlphaKey[] { new GradientAlphaKey(1.0f, 0.0f), new GradientAlphaKey(1.0f, 1.0f) }
        );

        colorBySpeed.color = new ParticleSystem.MinMaxGradient(gradient);
        colorBySpeed.range = new Vector2(3.0f, 7.0f);
    }

    void Update()
    {
        var noise = ps.noise;
        noise.octaveCount = (int)hSliderValueOctaves;
        noise.octaveMultiplier = hSliderValueOctaveMultiplier;
        noise.octaveScale = hSliderValueOctaveScale;
    }

    void OnGUI()
    {
        GUI.Label(new Rect(25, 40, 100, 30), "Octave Count");
        GUI.Label(new Rect(25, 80, 100, 30), "Octave Multiplier");
        GUI.Label(new Rect(25, 120, 100, 30), "Octave Scale");

        hSliderValueOctaves = GUI.HorizontalSlider(new Rect(135, 45, 100, 30), hSliderValueOctaves, 1.0f, 4.0f);
        hSliderValueOctaveMultiplier = GUI.HorizontalSlider(new Rect(135, 85, 100, 30), hSliderValueOctaveMultiplier, 0.0f, 1.0f);
        hSliderValueOctaveScale = GUI.HorizontalSlider(new Rect(135, 125, 100, 30), hSliderValueOctaveScale, 1.0f, 4.0f);
    }
}
```
