---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MainModule-randomizeRotationDirection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MainModule-randomizeRotationDirection.html"
source_sha256: 1dc3e34d8b31a78bd241ab615f0ab8e1497f47f5b7aadcbdfa6239aedf056030
---

**Method group is Obsolete**

# [ParticleSystem.MainModule](ParticleSystem.MainModule.md).randomizeRotationDirection

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
Obsolete 

public float randomizeRotationDirection;
```

### Description

Cause some particles to spin in the opposite direction.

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
        main.randomizeRotationDirection = hSliderValue;
    }

    void OnGUI()
    {
        hSliderValue = GUI.HorizontalSlider(new Rect(25, 25, 100, 30), hSliderValue, 0.0F, 1.0F);
    }
}
```
