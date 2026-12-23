---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MainModule-startSpeedMultiplier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MainModule-startSpeedMultiplier.html"
source_sha256: 36d88d29cccef970c152f5773df948678ba010f57dcc24fcdc8264505402e854
---

# [ParticleSystem.MainModule](ParticleSystem.MainModule.md).startSpeedMultiplier

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float startSpeedMultiplier;
```

### Description

A multiplier for [ParticleSystem.MainModule.startSpeed](ParticleSystem.MainModule-startSpeed.md).

Changing this property is more efficient than accessing the entire curve, if you only want to change the overall speed multiplier.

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
    }

    void Update()
    {
        var main = ps.main;
        main.startSpeedMultiplier = hSliderValue;
    }

    void OnGUI()
    {
        hSliderValue = GUI.HorizontalSlider(new Rect(25, 45, 100, 30), hSliderValue, 0.0F, 10.0F);
    }
}
```
