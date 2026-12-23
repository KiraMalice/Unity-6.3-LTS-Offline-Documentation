---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D-changeStopsCallbacks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D-changeStopsCallbacks.html"
source_sha256: 7808d2a4613994d52075b5d0e6efb1e7488f21b10adf4f0d3e496fc7e445d036
---

**Removed**

# [Physics2D](Physics2D.md).changeStopsCallbacks

## Declaration

```csharp
Obsolete 

public static bool changeStopsCallbacks;
```

### Description

Set whether the reporting of collisions callbacks immediately stops if any of the objects involved in the collision are deleted or moved.

During a collision callback, if either a Collider2D or Rigidbody2D that is taking part in that particular callback is deleted or moved then this property controls whether callbacks will continue for this contact or not.  
  
Additional resources: Collider2D, Rigidbody2D.
