---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticlePhysicsExtensions.GetSafeCollisionEventSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticlePhysicsExtensions.GetSafeCollisionEventSize.html"
source_sha256: c2be3fccdfe66f7279f0a378b9983604a9bfdd0726cc7be2715460bcbc275de4
---

# [ParticlePhysicsExtensions](ParticlePhysicsExtensions.md).GetSafeCollisionEventSize

## Declaration

```csharp
public static int GetSafeCollisionEventSize(ParticleSystem ps);
```

### Description

Safe array size for use with ParticleSystem.GetCollisionEvents.

This is guaranteed to be large enough to use with ParticleSystem.GetCollisionEvents for the current frame. GetCollisionEvents may return fewer elements for some GameObjects though.
