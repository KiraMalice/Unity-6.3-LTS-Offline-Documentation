---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.TrailModule-widthOverTrailMultiplier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.TrailModule-widthOverTrailMultiplier.html"
source_sha256: 6708e4ef333b6a1df63592e8cc407a0e79c9f73ad2c43cc9169f410711bde56b
---

# [ParticleSystem.TrailModule](ParticleSystem.TrailModule.md).widthOverTrailMultiplier

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float widthOverTrailMultiplier;
```

### Description

A multiplier for [ParticleSystem.TrailModule.widthOverTrail](ParticleSystem.TrailModule-widthOverTrail.md).

This is more efficient than accessing the whole curve, if you only want to change the overall width multiplier.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public bool widthOverTrail = true;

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
        if (widthOverTrail)
            trails.widthOverTrailMultiplier = 0.2f;
        else
            trails.widthOverTrailMultiplier = 1.0f;
    }

    void OnGUI()
    {
        widthOverTrail = GUI.Toggle(new Rect(25, 25, 200, 30), widthOverTrail, "Width over Trail");
    }
}
```
