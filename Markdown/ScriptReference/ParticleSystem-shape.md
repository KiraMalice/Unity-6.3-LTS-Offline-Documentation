---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem-shape.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem-shape.html"
source_sha256: 3f2bc9af59b8bb9fb1f0e79620aa08a35f181536b83835e5bbadcba5fa40c98d
---

# [ParticleSystem](ParticleSystem.md).shape

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.ShapeModule shape;
```

### Description

Script interface for the ShapeModule of a Particle System.

Configures the initial positions and directions of particles.  
  
Particle System modules do not need to be reassigned back to the system; they are interfaces and not independent objects.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour {
    public Mesh myMesh;

    void Start() {
        ParticleSystem ps = GetComponent<ParticleSystem>();
        var sh = ps.shape;
        sh.enabled = true;
        sh.shapeType = ParticleSystemShapeType.Mesh;
        sh.mesh = myMesh;
    }
}
```
