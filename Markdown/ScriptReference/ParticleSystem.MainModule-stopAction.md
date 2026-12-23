---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MainModule-stopAction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MainModule-stopAction.html"
source_sha256: a8dcc37091b007efc49076a4be46ebe61aadb2be36deb6493de15057a59e8acc
---

# [ParticleSystem.MainModule](ParticleSystem.MainModule.md).stopAction

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystemStopAction stopAction;
```

### Description

Select whether to Disable or Destroy the GameObject, or to call the [MonoBehaviour.OnParticleSystemStopped](MonoBehaviour.OnParticleSystemStopped.md) script Callback, when the Particle System stops and all particles have died.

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
        ps.Stop();

        var main = ps.main;
        main.loop = false;
        main.duration = 1.0f;
        main.stopAction = ParticleSystemStopAction.Destroy;

        ps.Play();
    }
}
```
