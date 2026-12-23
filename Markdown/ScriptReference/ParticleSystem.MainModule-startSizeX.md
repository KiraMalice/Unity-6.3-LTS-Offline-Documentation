---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MainModule-startSizeX.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MainModule-startSizeX.html"
source_sha256: b3498ea55330fef6108b5af0b6e4d8b63d3829f6db27dec6b524a7ffad1ece79
---

# [ParticleSystem.MainModule](ParticleSystem.MainModule.md).startSizeX

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.MinMaxCurve startSizeX;
```

### Description

The initial size of particles along the x-axis when the Particle System first spawns them.

Additional resources: [MinMaxCurve](ParticleSystem.MinMaxCurve.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public float hSliderValue = 1.0F;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var main = ps.main;
        main.startSize3D = true;
    }

    void Update()
    {
        var main = ps.main;
        main.startSizeX = hSliderValue;
    }

    void OnGUI()
    {
        hSliderValue = GUI.HorizontalSlider(new Rect(25, 45, 100, 30), hSliderValue, 0.0F, 10.0F);
    }
}
```
