---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.NoiseModule-strengthYMultiplier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.NoiseModule-strengthYMultiplier.html"
source_sha256: 9d6eb31e99e2a487e96f41a955da01efdfbfc36dc72e145c351a816146704fbf
---

# [ParticleSystem.NoiseModule](ParticleSystem.NoiseModule.md).strengthYMultiplier

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float strengthYMultiplier;
```

### Description

y-axis strength multiplier.

Changing this property is more efficient than accessing the entire curve, if you only want to change the overall strength multiplier.
Additional resources: [ParticleSystem.NoiseModule.strengthY](ParticleSystem.NoiseModule-strengthY.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public float hSliderValueStrengthX = 1.0f;
    public float hSliderValueStrengthY = 1.0f;
    public float hSliderValueStrengthZ = 1.0f;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var noise = ps.noise;
        noise.enabled = true;
        noise.separateAxes = true;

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
        noise.strengthXMultiplier = hSliderValueStrengthX;
        noise.strengthYMultiplier = hSliderValueStrengthY;
        noise.strengthZMultiplier = hSliderValueStrengthZ;
    }

    void OnGUI()
    {
        GUI.Label(new Rect(25, 40, 100, 30), "Strength X");
        GUI.Label(new Rect(25, 80, 100, 30), "Strength Y");
        GUI.Label(new Rect(25, 120, 100, 30), "Strength Z");

        hSliderValueStrengthX = GUI.HorizontalSlider(new Rect(135, 45, 100, 30), hSliderValueStrengthX, 0.0f, 5.0f);
        hSliderValueStrengthY = GUI.HorizontalSlider(new Rect(135, 85, 100, 30), hSliderValueStrengthY, 0.0f, 5.0f);
        hSliderValueStrengthZ = GUI.HorizontalSlider(new Rect(135, 125, 100, 30), hSliderValueStrengthZ, 0.0f, 5.0f);
    }
}
```
