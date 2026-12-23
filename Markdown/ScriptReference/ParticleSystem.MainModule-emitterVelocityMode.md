---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MainModule-emitterVelocityMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MainModule-emitterVelocityMode.html"
source_sha256: d8a76d4182c1f7e66ac50f3596c5fd8f0d47453e65970f8576660f8e0326868a
---

# [ParticleSystem.MainModule](ParticleSystem.MainModule.md).emitterVelocityMode

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystemEmitterVelocityMode emitterVelocityMode;
```

### Description

Control how the Particle System calculates its velocity, when moving in the world.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public ParticleSystemEmitterVelocityMode velocityMode;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();
    }

    void Update()
    {
        var main = ps.main;
        main.emitterVelocityMode = velocityMode;
    }

    void OnGUI()
    {
        velocityMode = (ParticleSystemEmitterVelocityMode)GUI.SelectionGrid(new Rect(25, 25, 300, 30), (int)velocityMode, new GUIContent[] { new GUIContent("Transform"), new GUIContent("Rigidbody") }, 2);
    }
}
```
