---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MainModule-prewarm.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MainModule-prewarm.html"
source_sha256: 96a857f90ce3df344242be17f1ccd2c1d05284da13102082003cab88afe78509
---

# [ParticleSystem.MainModule](ParticleSystem.MainModule.md).prewarm

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public bool prewarm;
```

### Description

If [ParticleSystem.MainModule.loop](ParticleSystem.MainModule-loop.md) is true, when you enable this property, the Particle System looks like it has already simulated for one loop when first becoming visible.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public bool usePrewarm;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var main = ps.main;
        main.loop = true;   // prewarm only works on looping systems

        Restart();
    }

    void OnGUI()
    {
        bool newPrewarm = GUI.Toggle(new Rect(10, 60, 200, 30), usePrewarm, "Use Prewarm");

        if (newPrewarm != usePrewarm)
        {
            usePrewarm = newPrewarm;
            Restart();
        }
    }

    void Restart()
    {
        ps.Stop();
        ps.Clear();

        var main = ps.main;
        main.prewarm = usePrewarm;

        ps.Play();
    }
}
```
