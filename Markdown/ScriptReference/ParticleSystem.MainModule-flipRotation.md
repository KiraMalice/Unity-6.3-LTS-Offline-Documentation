---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MainModule-flipRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MainModule-flipRotation.html"
source_sha256: e949918bc1c5e105deb4aaa096bd4d42db196adea0a2da9e664f65f593df4def
---

# [ParticleSystem.MainModule](ParticleSystem.MainModule.md).flipRotation

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float flipRotation;
```

### Description

Makes some particles spin in the opposite direction.

Set between 0 and 1. Higher values cause a higher proportion of particles to spin in the opposite direction.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public float hSliderValue = 0.0F;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var rot = ps.rotationOverLifetime;
        rot.enabled = true;
        rot.zMultiplier = 90.0f * Mathf.Deg2Rad;

        var psr = GetComponent<ParticleSystemRenderer>();
        psr.material = new Material(Shader.Find("Sprites/Default"));    // this material renders a square billboard, so we can see the rotation
    }

    void Update()
    {
        var main = ps.main;
        main.flipRotation = hSliderValue;
    }

    void OnGUI()
    {
        hSliderValue = GUI.HorizontalSlider(new Rect(25, 25, 100, 30), hSliderValue, 0.0F, 1.0F);
    }
}
```
