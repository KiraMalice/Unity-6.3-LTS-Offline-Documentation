---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem-rotationBySpeed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem-rotationBySpeed.html"
source_sha256: a2270dda41e34790b8d249c2fd3aad5106d8afc164e3e3fd55295399d968a4f0
---

# [ParticleSystem](ParticleSystem.md).rotationBySpeed

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.RotationBySpeedModule rotationBySpeed;
```

### Description

Script interface for the RotationBySpeedModule of a Particle System.

Rotate particles based on their speed.  
  
Particle System modules do not need to be reassigned back to the system; they are interfaces and not independent objects.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour {
    void Start() {
        ParticleSystem ps = GetComponent<ParticleSystem>();
        var rot = ps.rotationBySpeed;
        rot.enabled = true;

        AnimationCurve curve = new AnimationCurve();
        curve.AddKey(0.0f, 0.1f);
        curve.AddKey(0.75f, 0.6f);

        AnimationCurve curve2 = new AnimationCurve();
        curve2.AddKey(0.0f, 0.2f);
        curve2.AddKey(0.5f, 0.9f);

        rot.z = new ParticleSystem.MinMaxCurve(2.0f, curve, curve2);
    }
}
```
