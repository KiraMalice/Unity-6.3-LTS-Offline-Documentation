---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.SizeOverLifetimeModule-z.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.SizeOverLifetimeModule-z.html"
source_sha256: 93664208f404bb3ebad250f40c3ce888b1b2a461820bf5b55e00ca3a02bfd12f
---

# [ParticleSystem.SizeOverLifetimeModule](ParticleSystem.SizeOverLifetimeModule.md).z

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.MinMaxCurve z;
```

### Description

Size over lifetime curve for the z-axis.

This modules only uses this property for Mesh particles.
Additional resources: [MinMaxCurve](ParticleSystem.MinMaxCurve.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public float hSliderValueX = 1.0f;
    public float hSliderValueY = 1.0f;
    public float hSliderValueZ = 1.0f;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var sizeOverLifetime = ps.sizeOverLifetime;
        sizeOverLifetime.enabled = true;
        sizeOverLifetime.separateAxes = true;

        AnimationCurve curve = new AnimationCurve();
        curve.AddKey(0.0f, 0.0f);
        curve.AddKey(1.0f, 1.0f);

        ParticleSystem.MinMaxCurve minMaxCurve = new ParticleSystem.MinMaxCurve(1.0f, curve);

        sizeOverLifetime.x = minMaxCurve;
        sizeOverLifetime.y = minMaxCurve;
        sizeOverLifetime.z = minMaxCurve;

        var psr = GetComponent<ParticleSystemRenderer>();
        psr.material = new Material(Shader.Find("Sprites/Default"));    // this material renders a square billboard, making it easier to see the size
    }

    void Update()
    {
        var sizeOverLifetime = ps.sizeOverLifetime;
        sizeOverLifetime.xMultiplier = hSliderValueX;
        sizeOverLifetime.yMultiplier = hSliderValueY;
        sizeOverLifetime.zMultiplier = hSliderValueZ;
    }

    void OnGUI()
    {
        GUI.Label(new Rect(25, 40, 100, 30), "X");
        GUI.Label(new Rect(25, 80, 100, 30), "Y");
        GUI.Label(new Rect(25, 120, 100, 30), "Z");

        hSliderValueX = GUI.HorizontalSlider(new Rect(55, 45, 100, 30), hSliderValueX, 1.0f, 5.0f);
        hSliderValueY = GUI.HorizontalSlider(new Rect(55, 85, 100, 30), hSliderValueY, 1.0f, 5.0f);
        hSliderValueZ = GUI.HorizontalSlider(new Rect(55, 125, 100, 30), hSliderValueZ, 1.0f, 5.0f);
    }
}
```
