---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D-raycastsHitTriggers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D-raycastsHitTriggers.html"
source_sha256: 0c7910bae3af1b6d99c182d707ea3d23d8d8e7f8076f59af8263f6db9ee41919
---

**Removed**

# [Physics2D](Physics2D.md).raycastsHitTriggers

## Declaration

```csharp
Obsolete 

public static bool raycastsHitTriggers;
```

### Description

Set the raycasts to either detect or not detect Triggers.

A Collider can be set up to act as a *trigger* which will detect other Colliders entering its volume but won't physically collide with them. Often, it is desirable to avoid detecting trigger Colliders with raycasts because they don't represent solid objects. This property lets you choose whether or not raycasts should detect triggers.  
  
Additional resources: [Collider2D.isTrigger](Collider2D-isTrigger.md), [Raycast](Physics2D.Raycast.md).
