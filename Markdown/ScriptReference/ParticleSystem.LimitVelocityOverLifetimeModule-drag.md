---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.LimitVelocityOverLifetimeModule-drag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.LimitVelocityOverLifetimeModule-drag.html"
source_sha256: a5e1845d4b02fdd8f959808a7592860f1e72b15adacc6ca1ba7fbcd4979d9f1f
---

# [ParticleSystem.LimitVelocityOverLifetimeModule](ParticleSystem.LimitVelocityOverLifetimeModule.md).drag

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.MinMaxCurve drag;
```

### Description

Controls the amount of drag that this modules applies to the particle velocities.

Additional resources: [ParticleSystem.LimitVelocityOverLifetimeModule.multiplyDragByParticleSize](ParticleSystem.LimitVelocityOverLifetimeModule-multiplyDragByParticleSize.md), [ParticleSystem.LimitVelocityOverLifetimeModule.multiplyDragByParticleVelocity](ParticleSystem.LimitVelocityOverLifetimeModule-multiplyDragByParticleVelocity.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public float hSliderValueDrag = 1.0f;
    public bool hToggleUseSize = false;
    public bool hToggleUseVelocity = false;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var limitVelocityOverLifetime = ps.limitVelocityOverLifetime;
        limitVelocityOverLifetime.enabled = true;

        var main = ps.main;
        main.startSize = new ParticleSystem.MinMaxCurve(0.1f, 1.5f);
        main.startSpeed = new ParticleSystem.MinMaxCurve(0.5f, 5.0f);
    }

    void Update()
    {
        var limitVelocityOverLifetime = ps.limitVelocityOverLifetime;
        limitVelocityOverLifetime.drag = hSliderValueDrag;
        limitVelocityOverLifetime.multiplyDragByParticleSize = hToggleUseSize;
        limitVelocityOverLifetime.multiplyDragByParticleVelocity = hToggleUseVelocity;
    }

    void OnGUI()
    {
        GUI.Label(new Rect(25, 40, 100, 30), "Drag");

        hSliderValueDrag = GUI.HorizontalSlider(new Rect(135, 45, 100, 30), hSliderValueDrag, 0.0f, 3.0f);
        hToggleUseSize = GUI.Toggle(new Rect(25, 85, 200, 30), hToggleUseSize, "Multiply by Size");
        hToggleUseVelocity = GUI.Toggle(new Rect(25, 125, 200, 30), hToggleUseVelocity, "Multiply by Velocity");
    }
}
```
