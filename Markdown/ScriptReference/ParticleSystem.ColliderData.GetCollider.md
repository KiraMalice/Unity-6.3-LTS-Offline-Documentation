---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.ColliderData.GetCollider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.ColliderData.GetCollider.html"
source_sha256: 5391b32b0485d3fc0c948468e12ca4ab3050bf369d61a04f9534f993fe5dfd90
---

# [ParticleSystem.ColliderData](ParticleSystem.ColliderData.md).GetCollider

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public Component GetCollider(int particleIndex,
int colliderIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| particleIndex | The index of the particle event. |
| colliderIndex | The index of the collider to obtain. |

### Returns

**Component**
The Collider or Collider2D Component that a particle is interacting with.

### Description

Retrieve a specific Collider that a particle iss interacting with.
