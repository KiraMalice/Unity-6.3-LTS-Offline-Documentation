---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.RotationOverLifetimeModule-zMultiplier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.RotationOverLifetimeModule-zMultiplier.html"
source_sha256: 7c77d827b58a150e25450b96a2b5ba59653ec74b1f5d76c39898139225ac0d13
---

# [ParticleSystem.RotationOverLifetimeModule](ParticleSystem.RotationOverLifetimeModule.md).zMultiplier

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float zMultiplier;
```

### Description

Rotation multiplier around the z-axis.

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

        AnimationCurve curve = new AnimationCurve();
        curve.AddKey(0.0f, 0.0f);
        curve.AddKey(1.0f, 1.0f);

        rotationOverLifetime.zMultiplier = (Mathf.PI * 2.0f);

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
