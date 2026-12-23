---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.ForceOverLifetimeModule-randomized.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.ForceOverLifetimeModule-randomized.html"
source_sha256: 36bb36387200c7a2c3156d835e604dd1ca9c735d7618936dded5651124c33d40
---

# [ParticleSystem.ForceOverLifetimeModule](ParticleSystem.ForceOverLifetimeModule.md).randomized

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public bool randomized;
```

### Description

When randomly selecting values between two curves or constants, this flag causes the system to choose a new random force on each frame.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public bool randomized;
    public float hSliderValue = 30.0f;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var forceOverLifetime = ps.forceOverLifetime;
        forceOverLifetime.enabled = true;
    }

    void Update()
    {
        var forceOverLifetime = ps.forceOverLifetime;
        forceOverLifetime.randomized = randomized;
        forceOverLifetime.x = new ParticleSystem.MinMaxCurve(-hSliderValue, hSliderValue);
        forceOverLifetime.y = new ParticleSystem.MinMaxCurve(-hSliderValue, hSliderValue);
        forceOverLifetime.z = new ParticleSystem.MinMaxCurve(-hSliderValue, hSliderValue);
    }

    void OnGUI()
    {
        randomized = GUI.Toggle(new Rect(25, 45, 100, 30), randomized, "Randomized Per Frame");
        hSliderValue = GUI.HorizontalSlider(new Rect(25, 85, 100, 30), hSliderValue, 0.0f, 50.0f);
    }
}
```
