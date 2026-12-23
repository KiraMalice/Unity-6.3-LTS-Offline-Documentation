---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.ShapeModule-meshSpawnSpeed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.ShapeModule-meshSpawnSpeed.html"
source_sha256: dfff8a772c72bd5e3ab1a6ceac973efb4fbcf7d6bf944a34e9034752484b1e80
---

# [ParticleSystem.ShapeModule](ParticleSystem.ShapeModule.md).meshSpawnSpeed

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.MinMaxCurve meshSpawnSpeed;
```

### Description

In animated modes, this determines how quickly the particle emission position moves across the Mesh.

The value is specified in terms of the number of complete passes over the Mesh. A value of 2 would mean that the particle emission position traversed the Mesh twice per second.
Additional resources: [ParticleSystem.ShapeModule.meshSpawnMode](ParticleSystem.ShapeModule-meshSpawnMode.md), [ParticleSystemShapeMultiModeValue](ParticleSystemShapeMultiModeValue.md), [ParticleSystem.ShapeModule.shapeType](ParticleSystem.ShapeModule-shapeType.md).
