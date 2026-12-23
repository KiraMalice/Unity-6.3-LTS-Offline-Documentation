---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.RotationOverLifetimeModule-xMultiplier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.RotationOverLifetimeModule-xMultiplier.html"
source_sha256: 08965f4817ad4a082aba94e1d7e670a461206ea32b7a19dee5cd90824f945d6a
---

# [ParticleSystem.RotationOverLifetimeModule](ParticleSystem.RotationOverLifetimeModule.md).xMultiplier

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float xMultiplier;
```

### Description

Rotation multiplier around the x-axis.

Changing this property is more efficient than accessing the entire curve, if you only want to change the overall rotation multiplier.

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

        var rotationOverLifetime = ps.rotationOverLifetime;
        rotationOverLifetime.enabled = true;
        rotationOverLifetime.separateAxes = true;

        rotationOverLifetime.xMultiplier = (Mathf.PI * 2.0f);
        rotationOverLifetime.yMultiplier = 0.0f;
        rotationOverLifetime.zMultiplier = 0.0f;

        var psr = GetComponent<ParticleSystemRenderer>();
        psr.material = new Material(Shader.Find("Sprites/Default"));    // this material renders a square billboard, so we can see the rotation
    }

    void Update()
    {
        var main = ps.main;
        main.startLifetime = hSliderValue;
    }

    void OnGUI()
    {
        hSliderValue = GUI.HorizontalSlider(new Rect(25, 45, 100, 30), hSliderValue, 1.0f, 5.0f);
    }
}
```
