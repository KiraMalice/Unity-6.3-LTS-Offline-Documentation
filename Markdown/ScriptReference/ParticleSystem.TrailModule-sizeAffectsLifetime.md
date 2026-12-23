---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.TrailModule-sizeAffectsLifetime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.TrailModule-sizeAffectsLifetime.html"
source_sha256: 6655123f91d7c8b1e66ee7995d023216c285bfd06bf21617b284fa877d85cf4d
---

# [ParticleSystem.TrailModule](ParticleSystem.TrailModule.md).sizeAffectsLifetime

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public bool sizeAffectsLifetime;
```

### Description

Set whether the particle size acts as a multiplier on top of the trail lifetime.

Useful for making larger particles have longer trails.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public bool sizeAffectsLifetime = true;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var main = ps.main;
        main.startColor = new ParticleSystem.MinMaxGradient(Color.red, Color.yellow);
        main.startSize = new ParticleSystem.MinMaxCurve(0.01f, 1.0f);
        main.startLifetime = 1.5f;

        var trails = ps.trails;
        trails.enabled = true;

        var psr = GetComponent<ParticleSystemRenderer>();
        psr.trailMaterial = new Material(Shader.Find("Sprites/Default"));
    }

    void Update()
    {
        var trails = ps.trails;
        trails.sizeAffectsLifetime = sizeAffectsLifetime;
    }

    void OnGUI()
    {
        sizeAffectsLifetime = GUI.Toggle(new Rect(25, 25, 200, 30), sizeAffectsLifetime, "Size affects lifetime");
    }
}
```
