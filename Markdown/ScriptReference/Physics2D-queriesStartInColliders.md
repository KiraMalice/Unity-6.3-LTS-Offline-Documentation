---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D-queriesStartInColliders.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D-queriesStartInColliders.html"
source_sha256: 775390e37629815086415b9545ad51cfd7b3813ea0b7372928f7cce3d29099db
---

# [Physics2D](Physics2D.md).queriesStartInColliders

## Declaration

```csharp
public static bool queriesStartInColliders;
```

### Description

Set the raycasts or linecasts that start inside Colliders to detect or not detect those Colliders.

When performing a ray/line cast, the start point can begin inside a Collider. When this occurs, this property controls whether these Colliders are returned or not. When set to true, such Colliders are returned.  
  
Additional resources: [Raycast](Physics2D.Raycast.md), [Linecast](Physics2D.Linecast.md).
