---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.RotationBySpeedModule-y.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.RotationBySpeedModule-y.html"
source_sha256: b951142fd16a0dc7a2612e570a92910cc9d0fcdbb3bdd9c126dddaec93b20297
---

# [ParticleSystem.RotationBySpeedModule](ParticleSystem.RotationBySpeedModule.md).y

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.MinMaxCurve y;
```

### Description

Rotation by speed curve for the y-axis.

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

        var rotationBySpeed = ps.rotationBySpeed;
        rotationBySpeed.enabled = true;
        rotationBySpeed.separateAxes = true;

        AnimationCurve curve = new AnimationCurve();
        curve.AddKey(0.0f, 0.0f);
        curve.AddKey(1.0f, 1.0f);

        rotationBySpeed.x = 0.0f;
        rotationBySpeed.y = new ParticleSystem.MinMaxCurve(1.0f, curve);
        rotationBySpeed.z = 0.0f;
        rotationBySpeed.range = new Vector2(1.0f, 5.0f);

        var psr = GetComponent<ParticleSystemRenderer>();
        psr.material = new Material(Shader.Find("Sprites/Default"));    // this material renders a square billboard, so we can see the rotation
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
