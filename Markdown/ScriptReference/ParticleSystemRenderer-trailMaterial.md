---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemRenderer-trailMaterial.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemRenderer-trailMaterial.html"
source_sha256: c84de567a9d344da255fc16203b30548edc7df51c51c7c8ec7ba105a9173f270
---

# [ParticleSystemRenderer](ParticleSystemRenderer.md).trailMaterial

## Declaration

```csharp
public Material trailMaterial;
```

### Description

Set the Material that the TrailModule uses to attach trails to particles.

Additional resources: [ParticleSystem.trails](ParticleSystem-trails.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour {

    private ParticleSystem ps;
    public float hSliderValueRatio = 1.0f;

    void Start() {
        ps = GetComponent<ParticleSystem>();

        var main = ps.main;
        main.startColor = new ParticleSystem.MinMaxGradient(Color.red, Color.yellow);
        main.startSize = 0.1f;

        var trails = ps.trails;
        trails.enabled = true;

        var psr = GetComponent<ParticleSystemRenderer>();
        psr.trailMaterial = new Material(Shader.Find("Sprites/Default"));
    }

    void Update() {
        var trails = ps.trails;
        trails.ratio = hSliderValueRatio;
    }

    void OnGUI() {
        GUI.Label(new Rect(25, 40, 100, 30), "Ratio");

        hSliderValueRatio = GUI.HorizontalSlider(new Rect(55, 45, 100, 30), hSliderValueRatio, 0.0f, 1.0f);
    }
}
```
