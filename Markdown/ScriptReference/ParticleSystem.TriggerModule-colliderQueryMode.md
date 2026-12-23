---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.TriggerModule-colliderQueryMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.TriggerModule-colliderQueryMode.html"
source_sha256: 7f84723296af7c01bf06714b3be6a6da87763cdcef0b35bc93f2b78c09f0d1e8
---

# [ParticleSystem.TriggerModule](ParticleSystem.TriggerModule.md).colliderQueryMode

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystemColliderQueryMode colliderQueryMode;
```

### Description

Determines whether collider information is available when calling [[ParticleSystem::GetTriggerParticles]].

Use this option if you need to know which Colliders particles interacted with, inside the OnParticleTrigger callback.  
  
Using it has an impact on performance, therefore it is disabled by default.
