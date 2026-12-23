---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.TrailModule-mode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.TrailModule-mode.html"
source_sha256: 8145a3aee94a5c918bb67e6dba4fe5c5bf4812a2e46e9700ea0797ff029fc748
---

# [ParticleSystem.TrailModule](ParticleSystem.TrailModule.md).mode

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystemTrailMode mode;
```

### Description

Choose how the system generates the particle trails.

Additional resources: [ParticleSystemTrailMode](ParticleSystemTrailMode.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public bool ribbonMode = false;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var main = ps.main;
        main.startColor = new ParticleSystem.MinMaxGradient(Color.red, Color.yellow);
        main.startSize = 0.1f;
        main.startLifetime = 2.5f;
        main.gravityModifierMultiplier = 0.2f;

        var trails = ps.trails;
        trails.enabled = true;

        var psr = GetComponent<ParticleSystemRenderer>();
        psr.trailMaterial = new Material(Shader.Find("Sprites/Default"));
    }

    void Update()
    {
        var trails = ps.trails;
        trails.mode = ribbonMode ? ParticleSystemTrailMode.Ribbon : ParticleSystemTrailMode.PerParticle;
    }

    void OnGUI()
    {
        ribbonMode = GUI.Toggle(new Rect(25, 25, 200, 30), ribbonMode, "Ribbon mode");
    }
}
```
