---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem-colorBySpeed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem-colorBySpeed.html"
source_sha256: 548904da86df8f8aa712af9959f72891222eaea5ba7d1754fec18cd7dfdf3013
---

# [ParticleSystem](ParticleSystem.md).colorBySpeed

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.ColorBySpeedModule colorBySpeed;
```

### Description

Script interface for the ColorByLifetimeModule of a Particle System.

This module assigns colors to the particles based on the speed that they are travelling.  
  
Particle System modules do not need to be reassigned back to the system; they are interfaces and not independent objects.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour {
    void Start() {
        ParticleSystem ps = GetComponent<ParticleSystem>();
        var col = ps.colorBySpeed;
        col.enabled = true;

            Gradient grad = new Gradient();
            grad.SetKeys( new GradientColorKey[] { new GradientColorKey(Color.blue, 0.0f), new GradientColorKey(Color.red, 1.0f) }, new GradientAlphaKey[] { new GradientAlphaKey(1.0f, 0.0f), new GradientAlphaKey(0.0f, 1.0f) } );

            col.color = grad;
    }
}
```
