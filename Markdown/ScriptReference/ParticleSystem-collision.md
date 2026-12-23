---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem-collision.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem-collision.html"
source_sha256: cb776c3399deea5d185f7ff203350a7e77e5b7369bdd29be3eaaf51855a27812
---

# [ParticleSystem](ParticleSystem.md).collision

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.CollisionModule collision;
```

### Description

Script interface for the CollisionModule of a Particle System.

This module allows particles to collide with a predefined list of planes, or with the 2D and 3D physics worlds.  
  
Particle System modules do not need to be reassigned back to the system; they are interfaces and not independent objects.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour {
    void Start() {
        ParticleSystem ps = GetComponent<ParticleSystem>();
        var coll = ps.collision;
        coll.enabled = true;
        coll.bounce = 0.5f;
    }
}
```
