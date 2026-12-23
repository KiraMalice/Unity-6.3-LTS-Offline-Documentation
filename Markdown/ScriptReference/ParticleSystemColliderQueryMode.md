---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemColliderQueryMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemColliderQueryMode.html"
source_sha256: e5735d88abb9151b579a3bcfa063c5a6f7eb1220c8073f6d0f78a621f2804016
---

# ParticleSystemColliderQueryMode

enumeration

## Declaration

```csharp

```

### Description

Whether collider information is available when using the [[ParticleSystem::GetTriggerParticles]] method.

### Properties

| Property | Description |
| --- | --- |
| [Disabled](ParticleSystemColliderQueryMode.Disabled.md) | [[ParticleSystem::GetTriggerParticles]] does not return any information about which colliders each particle is interacting with. |
| [One](ParticleSystemColliderQueryMode.One.md) | [[ParticleSystem::GetTriggerParticles]] may only return one collider that each particle is interacting with. |
| [All](ParticleSystemColliderQueryMode.All.md) | [[ParticleSystem::GetTriggerParticles]] returns all colliders that each particle is interacting with. |
