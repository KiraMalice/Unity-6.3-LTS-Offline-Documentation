---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.RotationBySpeedModule-range.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.RotationBySpeedModule-range.html"
source_sha256: 75adfac162c37c55f2041684fed3affe37394bcc82104e23860d5a6f7b826852
---

# [ParticleSystem.RotationBySpeedModule](ParticleSystem.RotationBySpeedModule.md).range

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public Vector2 range;
```

### Description

Set the minimum and maximum speeds that this module applies the rotation curve between.

Additional resources: ParticleSystem.RotationBySpeedModule.angularVelocity.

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

        AnimationCurve curve = new AnimationCurve();
        curve.AddKey(0.0f, 0.0f);
        curve.AddKey(1.0f, 1.0f);

        rotationBySpeed.z = new ParticleSystem.MinMaxCurve(1.0f, curve);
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
