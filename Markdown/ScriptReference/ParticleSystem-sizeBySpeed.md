---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem-sizeBySpeed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem-sizeBySpeed.html"
source_sha256: f288e64faf7e6912688643066a4eb2311b03d2945a26c716a4dda30e68393579
---

# [ParticleSystem](ParticleSystem.md).sizeBySpeed

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.SizeBySpeedModule sizeBySpeed;
```

### Description

Script interface for the SizeBySpeedModule of a Particle System.

This module controls the size of particles based on their speeds.  
  
Particle System modules do not need to be reassigned back to the system; they are interfaces and not independent objects.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour {
    void Start() {
        ParticleSystem ps = GetComponent<ParticleSystem>();
        var ss = ps.sizeBySpeed;
        ss.enabled = true;
        ss.range = new Vector2(0.0f, 2.0f);

        AnimationCurve curve = new AnimationCurve();
        curve.AddKey(0.0f, 0.1f);
        curve.AddKey(0.75f, 1.0f);
        ss.size = new ParticleSystem.MinMaxCurve(10.0f, curve);
    }
}
```
