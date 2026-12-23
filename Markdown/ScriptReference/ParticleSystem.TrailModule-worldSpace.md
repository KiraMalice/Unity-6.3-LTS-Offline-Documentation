---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.TrailModule-worldSpace.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.TrailModule-worldSpace.html"
source_sha256: 5617bc5a1cd17dc8f522863d6e0c91ca76b1867240bbb4835831dcd91a9bdf6c
---

# [ParticleSystem.TrailModule](ParticleSystem.TrailModule.md).worldSpace

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public bool worldSpace;
```

### Description

Drop new trail points in world space, regardless of Particle System Simulation Space.

When set to true, trails are always in world space, and do not move relative to the Transform component.
When set to false, trails move with the Particle System Transform, if also using local Simulation Space.
Additional resources: [ParticleSystem.MainModule.simulationSpace](ParticleSystem.MainModule-simulationSpace.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public bool worldSpace = true;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var main = ps.main;
        main.startColor = new ParticleSystem.MinMaxGradient(Color.red, Color.yellow);
        main.startSize = 0.1f;
        main.startLifetime = 0.5f;

        var trails = ps.trails;
        trails.enabled = true;

        var psr = GetComponent<ParticleSystemRenderer>();
        psr.trailMaterial = new Material(Shader.Find("Sprites/Default"));
    }

    void Update()
    {
        ps.transform.position = new Vector3(Mathf.Sin(Time.time * 2.0f) * 2.0f, 0.0f, 0.0f);

        var trails = ps.trails;
        trails.worldSpace = worldSpace;
    }

    void OnGUI()
    {
        worldSpace = GUI.Toggle(new Rect(25, 25, 200, 30), worldSpace, "World Space");
    }
}
```
