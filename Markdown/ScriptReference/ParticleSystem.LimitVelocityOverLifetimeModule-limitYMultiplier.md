---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.LimitVelocityOverLifetimeModule-limitYMultiplier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.LimitVelocityOverLifetimeModule-limitYMultiplier.html"
source_sha256: 580bb53a9cc7c11ee37f3e2f506a2a1eb3fdd03c50d12f682e8c944bbce22f15
---

# [ParticleSystem.LimitVelocityOverLifetimeModule](ParticleSystem.LimitVelocityOverLifetimeModule.md).limitYMultiplier

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float limitYMultiplier;
```

### Description

Change the limit multiplier on the y-axis.

Changing this property is more efficient than accessing the entire curve, if you only want to change the overall limit multiplier.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public float hSliderValueSpeedX = 0.0f;
    public float hSliderValueSpeedY = 0.0f;
    public float hSliderValueSpeedZ = 0.0f;
    public float hSliderValueDampen = 0.1f;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var limitVelocityOverLifetime = ps.limitVelocityOverLifetime;
        limitVelocityOverLifetime.enabled = true;
        limitVelocityOverLifetime.separateAxes = true;
    }

    void Update()
    {
        var limitVelocityOverLifetime = ps.limitVelocityOverLifetime;
        limitVelocityOverLifetime.limitXMultiplier = hSliderValueSpeedX;
        limitVelocityOverLifetime.limitYMultiplier = hSliderValueSpeedY;
        limitVelocityOverLifetime.limitZMultiplier = hSliderValueSpeedZ;
        limitVelocityOverLifetime.dampen = hSliderValueDampen;
    }

    void OnGUI()
    {
        GUI.Label(new Rect(25, 40, 100, 30), "Speed Limit X");
        GUI.Label(new Rect(25, 80, 100, 30), "Speed Limit Y");
        GUI.Label(new Rect(25, 120, 100, 30), "Speed Limit Z");
        GUI.Label(new Rect(25, 160, 100, 30), "Dampen");

        hSliderValueSpeedX = GUI.HorizontalSlider(new Rect(135, 45, 100, 30), hSliderValueSpeedX, 0.0f, 2.0f);
        hSliderValueSpeedY = GUI.HorizontalSlider(new Rect(135, 85, 100, 30), hSliderValueSpeedY, 0.0f, 2.0f);
        hSliderValueSpeedZ = GUI.HorizontalSlider(new Rect(135, 125, 100, 30), hSliderValueSpeedZ, 0.0f, 2.0f);
        hSliderValueDampen = GUI.HorizontalSlider(new Rect(135, 165, 100, 30), hSliderValueDampen, 0.0f, 1.0f);
    }
}
```
