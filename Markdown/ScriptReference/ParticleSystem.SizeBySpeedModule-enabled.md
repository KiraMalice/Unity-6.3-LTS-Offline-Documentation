---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.SizeBySpeedModule-enabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.SizeBySpeedModule-enabled.html"
source_sha256: b367f6f6525d0e5bc794b38c0dfa4f2b9fd4807c87a333cc463ce551cb2d4349
---

# [ParticleSystem.SizeBySpeedModule](ParticleSystem.SizeBySpeedModule.md).enabled

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public bool enabled;
```

### Description

Specifies whether the SizeBySpeedModule is enabled or disabled.

Additional resources: [ParticleSystem.sizeBySpeed](ParticleSystem-sizeBySpeed.md).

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

        var sizeBySpeed = ps.sizeBySpeed;
        sizeBySpeed.enabled = true;

        AnimationCurve curve = new AnimationCurve();
        curve.AddKey(0.0f, 0.0f);
        curve.AddKey(1.0f, 1.0f);

        sizeBySpeed.size = new ParticleSystem.MinMaxCurve(1.0f, curve);
        sizeBySpeed.range = new Vector2(0.9f, 5.0f);

        var psr = GetComponent<ParticleSystemRenderer>();
        psr.material = new Material(Shader.Find("Sprites/Default"));    // this material renders a square billboard, making it easier to see the size
    }

    void Update()
    {
        var main = ps.main;
        main.startSpeed = hSliderValue;
    }

    void OnGUI()
    {
        hSliderValue = GUI.HorizontalSlider(new Rect(25, 45, 100, 30), hSliderValue, 1.0f, 5.0f);
    }
}
```
