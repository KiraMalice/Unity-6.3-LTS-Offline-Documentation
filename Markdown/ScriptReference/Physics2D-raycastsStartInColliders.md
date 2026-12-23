---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D-raycastsStartInColliders.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D-raycastsStartInColliders.html"
source_sha256: 35625db9f584b89d1e5e01824f11318c311de16ebad8a997a9c8daa92820a66b
---

**Removed**

# [Physics2D](Physics2D.md).raycastsStartInColliders

## Declaration

```csharp
Obsolete 

public static bool raycastsStartInColliders;
```

### Description

Do ray/line casts that start inside a Collider(s) detect those Collider(s)?

When performing a ray/line cast, the start point can begin inside a Collider. When this occurs, this property controls whether these Colliders are returned or not. When set to true, such Colliders are returned.  
  
Additional resources: [Raycast](Physics2D.Raycast.md), [Linecast](Physics2D.Linecast.md).
