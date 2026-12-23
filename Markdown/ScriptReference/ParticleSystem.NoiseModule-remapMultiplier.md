---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.NoiseModule-remapMultiplier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.NoiseModule-remapMultiplier.html"
source_sha256: 130690f2c97132caba2a999528aef230a6cadadba92b2debac87dc3d7f0bdf1f
---

# [ParticleSystem.NoiseModule](ParticleSystem.NoiseModule.md).remapMultiplier

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float remapMultiplier;
```

### Description

Remap multiplier.

Changing this property is more efficient than accessing the entire curve, if you only want to change the overall remap multiplier.
Additional resources: [ParticleSystem.NoiseModule.remap](ParticleSystem.NoiseModule-remap.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public float hSliderValueRemap = 1.0f;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var noise = ps.noise;
        noise.enabled = true;
        noise.remapEnabled = true;

        // An unusual curve to show off different noise behavior (See curve preview in the Inspector)
        AnimationCurve ourCurve;
        ourCurve = new AnimationCurve();
        ourCurve.AddKey(0.0f, 0.0f);
        ourCurve.AddKey(0.45f, -0.75f);
        ourCurve.AddKey(0.50f, 1.0f);
        ourCurve.AddKey(0.55f, -0.75f);
        ourCurve.AddKey(1.0f, 0.0f);
        noise.remap = new ParticleSystem.MinMaxCurve(1.0f, ourCurve);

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
        noise.remapMultiplier = hSliderValueRemap;
    }

    void OnGUI()
    {
        GUI.Label(new Rect(25, 40, 100, 30), "Remap");

        hSliderValueRemap = GUI.HorizontalSlider(new Rect(135, 45, 100, 30), hSliderValueRemap, 0.0f, 1.0f);
    }
}
```
