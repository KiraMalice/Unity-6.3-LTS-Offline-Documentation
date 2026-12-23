---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MainModule-startLifetimeMultiplier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MainModule-startLifetimeMultiplier.html"
source_sha256: d0f26fc31251be7598200bdb8d6abc98ed6371695fbdec737a74f5bfddeb749f
---

# [ParticleSystem.MainModule](ParticleSystem.MainModule.md).startLifetimeMultiplier

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float startLifetimeMultiplier;
```

### Description

A multiplier for [ParticleSystem.MainModule.startLifetime](ParticleSystem.MainModule-startLifetime.md).

Changing this property is more efficient than accessing the entire curve, if you only want to change the overall lifetime multiplier.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public float hSliderValue = 1.0F;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();
    }

    void Update()
    {
        var main = ps.main;
        main.startLifetimeMultiplier = hSliderValue;
    }

    void OnGUI()
    {
        hSliderValue = GUI.HorizontalSlider(new Rect(25, 45, 100, 30), hSliderValue, 0.0F, 5.0F);
    }
}
```
