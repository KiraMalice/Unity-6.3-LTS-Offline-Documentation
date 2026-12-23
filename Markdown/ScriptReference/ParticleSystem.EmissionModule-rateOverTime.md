---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.EmissionModule-rateOverTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.EmissionModule-rateOverTime.html"
source_sha256: a8ff4c8530e365941cd32b140926d7562a4ac7923ca5f9edb103ea079b0a075e
---

# [ParticleSystem.EmissionModule](ParticleSystem.EmissionModule.md).rateOverTime

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.MinMaxCurve rateOverTime;
```

### Description

The rate at which the emitter spawns new particles over time.

Additional resources: [MinMaxCurve](ParticleSystem.MinMaxCurve.md), [ParticleSystem.EmissionModule.rateOverDistance](ParticleSystem.EmissionModule-rateOverDistance.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public float hSliderValue = 5.0f;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();
    }

    void Update()
    {
        var emission = ps.emission;
        emission.rateOverTime = hSliderValue;
    }

    void OnGUI()
    {
        hSliderValue = GUI.HorizontalSlider(new Rect(25, 45, 100, 30), hSliderValue, 5.0f, 200.0f);
    }
}
```
