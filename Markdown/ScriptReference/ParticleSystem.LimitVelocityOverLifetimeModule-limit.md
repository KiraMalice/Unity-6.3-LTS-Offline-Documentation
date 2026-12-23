---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.LimitVelocityOverLifetimeModule-limit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.LimitVelocityOverLifetimeModule-limit.html"
source_sha256: e98139006219d3d6a2ea5bd38bc4f047fa79a34e192ba541e51d20f0f09b4266
---

# [ParticleSystem.LimitVelocityOverLifetimeModule](ParticleSystem.LimitVelocityOverLifetimeModule.md).limit

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.MinMaxCurve limit;
```

### Description

Maximum velocity curve, when not using one curve per axis.

Additional resources: [MinMaxCurve](ParticleSystem.MinMaxCurve.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public bool moduleEnabled = true;
    public float hSliderValueSpeed = 0.0f;
    public float hSliderValueDampen = 0.1f;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();
    }

    void Update()
    {
        var limitVelocityOverLifetime = ps.limitVelocityOverLifetime;
        limitVelocityOverLifetime.enabled = moduleEnabled;
        limitVelocityOverLifetime.limit = hSliderValueSpeed;
        limitVelocityOverLifetime.dampen = hSliderValueDampen;
    }

    void OnGUI()
    {
        moduleEnabled = GUI.Toggle(new Rect(25, 45, 200, 30), moduleEnabled, "Enabled");

        GUI.Label(new Rect(25, 80, 100, 30), "Speed Limit");
        GUI.Label(new Rect(25, 120, 100, 30), "Dampen");

        hSliderValueSpeed = GUI.HorizontalSlider(new Rect(95, 85, 100, 30), hSliderValueSpeed, 0.0f, 2.0f);
        hSliderValueDampen = GUI.HorizontalSlider(new Rect(95, 125, 100, 30), hSliderValueDampen, 0.0f, 1.0f);
    }
}
```
