---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MainModule-startSizeYMultiplier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MainModule-startSizeYMultiplier.html"
source_sha256: 55fa369921aeb7b4590692efc61695367da5416f2b5b2bc0b85e2899d37e3dca
---

# [ParticleSystem.MainModule](ParticleSystem.MainModule.md).startSizeYMultiplier

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float startSizeYMultiplier;
```

### Description

A multiplier for [ParticleSystem.MainModule.startSizeY](ParticleSystem.MainModule-startSizeY.md).

Changing this property is more efficient than accessing the entire curve, if you only want to change the overall size multiplier.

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
        main.startSizeYMultiplier = hSliderValue;
    }

    void OnGUI()
    {
        hSliderValue = GUI.HorizontalSlider(new Rect(25, 45, 100, 30), hSliderValue, 0.0F, 10.0F);
    }
}
```
