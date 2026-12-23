---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.ForceOverLifetimeModule-xMultiplier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.ForceOverLifetimeModule-xMultiplier.html"
source_sha256: 6ccef7a857255a6593c4f117672ba816f247d111fb96e76e56a4028500c8b2c9
---

# [ParticleSystem.ForceOverLifetimeModule](ParticleSystem.ForceOverLifetimeModule.md).xMultiplier

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float xMultiplier;
```

### Description

Defines the x-axis multiplier.

Changing this property is more efficient than accessing the entire curve, if you only want to change the overall x-axis multiplier.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public bool moduleEnabled = true;
    public float hSliderValue = 10.0f;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();
    }

    void Update()
    {
        var forceOverLifetime = ps.forceOverLifetime;
        forceOverLifetime.enabled = moduleEnabled;
        forceOverLifetime.xMultiplier = hSliderValue;
    }

    void OnGUI()
    {
        moduleEnabled = GUI.Toggle(new Rect(25, 45, 100, 30), moduleEnabled, "Enabled");
        hSliderValue = GUI.HorizontalSlider(new Rect(25, 85, 100, 30), hSliderValue, -50.0f, 50.0f);
    }
}
```
