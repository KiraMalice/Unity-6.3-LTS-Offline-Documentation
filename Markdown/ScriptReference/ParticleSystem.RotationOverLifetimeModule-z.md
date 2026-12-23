---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.RotationOverLifetimeModule-z.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.RotationOverLifetimeModule-z.html"
source_sha256: f7bfbfed0a32cf7340d07c496b8e23c664f549caac71abef1b8b179acc11c6f8
---

# [ParticleSystem.RotationOverLifetimeModule](ParticleSystem.RotationOverLifetimeModule.md).z

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.MinMaxCurve z;
```

### Description

Rotation over lifetime curve for the z-axis.

Additional resources: [MinMaxCurve](ParticleSystem.MinMaxCurve.md).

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

        AnimationCurve curve = new AnimationCurve();
        curve.AddKey(0.0f, 0.0f);
        curve.AddKey(1.0f, 1.0f);

        rotationOverLifetime.z = new ParticleSystem.MinMaxCurve(Mathf.PI * 2.0f, curve);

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
