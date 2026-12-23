---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D-deleteStopsCallbacks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D-deleteStopsCallbacks.html"
source_sha256: e188220f72be11a2143d155eedd9ced46beecd4e1b4cc62d3cd878a549ccb81a
---

**Removed**

# [Physics2D](Physics2D.md).deleteStopsCallbacks

## Declaration

```csharp
Obsolete 

public static bool deleteStopsCallbacks;
```

### Description

Set whether to continue or stop the proccesing of collision callbacks if any of the objects involved in the collision are deleted.

During a collision callback, if either a Collider2D or Rigidbody2D that is taking part in that particular callback is deleted then this property controls whether callbacks will continue for this contact or not.  
  
Additional resources: Collider2D, Rigidbody2D.
