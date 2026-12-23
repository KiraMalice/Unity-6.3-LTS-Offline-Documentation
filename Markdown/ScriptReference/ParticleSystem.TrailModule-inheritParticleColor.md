---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.TrailModule-inheritParticleColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.TrailModule-inheritParticleColor.html"
source_sha256: e56db73ffb4dacd2d13c22f33951a19c6077f9240a90ca6f3a624be2abc98e93
---

# [ParticleSystem.TrailModule](ParticleSystem.TrailModule.md).inheritParticleColor

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public bool inheritParticleColor;
```

### Description

Toggle whether the trail inherits the particle color as its starting color.

When enabled, this applies any Trail module color overrides on top of the particle color.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public bool inheritParticleColor = true;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var main = ps.main;
        main.startColor = new ParticleSystem.MinMaxGradient(Color.red, Color.yellow);
        main.startSize = 0.1f;

        var trails = ps.trails;
        trails.enabled = true;

        var psr = GetComponent<ParticleSystemRenderer>();
        psr.trailMaterial = new Material(Shader.Find("Sprites/Default"));
    }

    void Update()
    {
        var trails = ps.trails;
        trails.inheritParticleColor = inheritParticleColor;
    }

    void OnGUI()
    {
        inheritParticleColor = GUI.Toggle(new Rect(25, 25, 200, 30), inheritParticleColor, "Inherit Particle Color");
    }
}
```
