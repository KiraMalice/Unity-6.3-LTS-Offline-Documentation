---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticlePhysicsExtensions.GetCollisionEvents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticlePhysicsExtensions.GetCollisionEvents.html"
source_sha256: 516d0216a38c126f3513fa6d6f5219f41b1fdbe57332d6c1182411fb1032dfca
---

# [ParticlePhysicsExtensions](ParticlePhysicsExtensions.md).GetCollisionEvents

## Declaration

```csharp
public static int GetCollisionEvents(ParticleSystem ps,
GameObject go,
List<ParticleCollisionEvent> collisionEvents);
```

### Parameters

| Parameter | Description |
| --- | --- |
| go | The GameObject for which to retrieve collision events. |
| collisionEvents | Array to write collision events to. |
| ps | The Particle System that owns the potentially colliding particles. |

### Returns

**int**
The number of collision events.

### Description

Get the particle collision events for a GameObject. Returns the number of events written to the array.

This method is typically called from [MonoBehaviour.OnParticleCollision](MonoBehaviour.OnParticleCollision.md) in response to a collision callback.  
  
If the array used is too short, the list of collision events will be truncated. This means you will not have every event that occurred. To avoid this use [ParticlePhysicsExtensions.GetSafeCollisionEventSize](ParticlePhysicsExtensions.GetSafeCollisionEventSize.md) to determine an appropriate array size prior the call.  
  
Additional resources: [MonoBehaviour.OnParticleCollision](MonoBehaviour.OnParticleCollision.md).

---

## Declaration

```csharp
Obsolete 


public static int GetCollisionEvents(ParticleSystem ps,
GameObject go,
ParticleCollisionEvent[] collisionEvents);
```

### Description

Deprecated: Use the overload that takes a List. That overload doesn't create garbage.
