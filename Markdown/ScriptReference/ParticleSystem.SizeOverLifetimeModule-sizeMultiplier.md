---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.SizeOverLifetimeModule-sizeMultiplier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.SizeOverLifetimeModule-sizeMultiplier.html"
source_sha256: 441363d13c00378cafe7f6fae4f1326c45893805b1149142e96b9ecf17a1cb07
---

# [ParticleSystem.SizeOverLifetimeModule](ParticleSystem.SizeOverLifetimeModule.md).sizeMultiplier

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float sizeMultiplier;
```

### Description

A multiplier for [ParticleSystem.SizeOverLifetimeModule.size](ParticleSystem.SizeOverLifetimeModule-size.md).

Changing this property is more efficient than accessing the entire curve, if you only want to change the overall size multiplier.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public float hSliderValue = 1.0f;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var sizeOverLifetime = ps.sizeOverLifetime;
        sizeOverLifetime.enabled = true;
        sizeOverLifetime.sizeMultiplier = 1.0f;

        var psr = GetComponent<ParticleSystemRenderer>();
        psr.material = new Material(Shader.Find("Sprites/Default"));    // this material renders a square billboard, making it easier to see the size
    }

    void Update()
    {
        var main = ps.main;
        main.startLifetimeMultiplier = hSliderValue;
    }

    void OnGUI()
    {
        hSliderValue = GUI.HorizontalSlider(new Rect(25, 45, 100, 30), hSliderValue, 1.0f, 5.0f);
    }
}
```
