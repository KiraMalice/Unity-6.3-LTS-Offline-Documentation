---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision-thisBody.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision-thisBody.html"
source_sha256: 9f3c2486dbb1d8b495f517439a47f54eb9ab04eb4d06289808a437b43972569f
---

# [Collision](Collision.md).thisBody

## Declaration

```csharp
public Component thisBody;
```

### Description

The [Rigidbody](Rigidbody.md) or [ArticulationBody](ArticulationBody.md) of the collider that received the [Collision](Collision.md) event (Read Only).

The [Rigidbody](Rigidbody.md) or [ArticulationBody](ArticulationBody.md) of the collider that received the [Collision](Collision.md) event. If the collider doesn't have a rigid or articulation body attached, this returns `null`.
