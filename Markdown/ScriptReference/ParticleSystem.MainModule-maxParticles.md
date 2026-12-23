---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MainModule-maxParticles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MainModule-maxParticles.html"
source_sha256: 82c6358c29cfa08dae089ced3dcec5c5c76bf8e622db5ca5133b1c937ca7dfca
---

# [ParticleSystem.MainModule](ParticleSystem.MainModule.md).maxParticles

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public int maxParticles;
```

### Description

The maximum number of particles to emit.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    public float hSliderValue = 0.0F;
    private ParticleSystem ps;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();
    }

    void Update()
    {
        var main = ps.main;
        main.maxParticles = Mathf.RoundToInt(hSliderValue);
    }

    void OnGUI()
    {
        hSliderValue = GUI.HorizontalSlider(new Rect(25, 25, 100, 30), hSliderValue, 0.0F, 100.0F);
    }
}
```
