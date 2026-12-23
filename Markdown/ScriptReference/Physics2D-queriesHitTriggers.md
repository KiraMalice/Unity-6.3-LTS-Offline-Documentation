---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D-queriesHitTriggers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D-queriesHitTriggers.html"
source_sha256: 05962fea76581979f8caeb45303ddd262416fdf6176cef1689e84978de27c007
---

# [Physics2D](Physics2D.md).queriesHitTriggers

## Declaration

```csharp
public static bool queriesHitTriggers;
```

### Description

Do raycasts detect Colliders configured as triggers?

A Collider can be set up to act as a *trigger* which will detect other Colliders entering its volume but won't physically collide with them. Often, it is desirable to avoid detecting trigger Colliders with raycasts because they don't represent solid objects. This property lets you choose whether or not raycasts should detect triggers.  
  
Additional resources: [Collider2D.isTrigger](Collider2D-isTrigger.md), [Raycast](Physics2D.Raycast.md).
