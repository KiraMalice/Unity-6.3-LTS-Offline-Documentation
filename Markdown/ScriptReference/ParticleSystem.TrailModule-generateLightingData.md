---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.TrailModule-generateLightingData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.TrailModule-generateLightingData.html"
source_sha256: 9b3b405f224d9e6e6363a9dfa587c25632be1bda6a84df96998f64b321cc30cd
---

# [ParticleSystem.TrailModule](ParticleSystem.TrailModule.md).generateLightingData

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public bool generateLightingData;
```

### Description

Configures the trails to generate Normals and Tangents. With this data, Scene lighting can affect the trails via Normal Maps and the Unity Standard Shader, or your own custom-built Shaders.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var main = ps.main;
        main.startSize = 0.1f;

        var trails = ps.trails;
        trails.enabled = true;
        trails.generateLightingData = true;

        var psr = GetComponent<ParticleSystemRenderer>();
        psr.trailMaterial = new Material(Shader.Find("Standard"));
    }
}
```
