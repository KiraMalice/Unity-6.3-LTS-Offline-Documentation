---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.TrailModule-sizeAffectsWidth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.TrailModule-sizeAffectsWidth.html"
source_sha256: 953dc17896e68633bbcaedcd1ebf943a3a26c14297813837f8aa4557d6b90d95
---

# [ParticleSystem.TrailModule](ParticleSystem.TrailModule.md).sizeAffectsWidth

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public bool sizeAffectsWidth;
```

### Description

Set whether the particle size acts as a multiplier on top of the trail width.

Useful for making larger particles have wider trails.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public bool sizeAffectsWidth = true;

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
        trails.sizeAffectsWidth = sizeAffectsWidth;
    }

    void OnGUI()
    {
        sizeAffectsWidth = GUI.Toggle(new Rect(25, 25, 200, 30), sizeAffectsWidth, "Size affects width");
    }
}
```
