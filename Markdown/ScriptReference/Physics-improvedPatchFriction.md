---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics-improvedPatchFriction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics-improvedPatchFriction.html"
source_sha256: a6b5bc3fa9844424789fe89ba6e8b7dce79e7d99074e6267c351c8e3ac9b197f
---

# [Physics](Physics.md).improvedPatchFriction

## Declaration

```csharp
public static bool improvedPatchFriction;
```

### Description

Enables an improved patch friction mode that guarantees static and dynamic friction do not exceed analytical results.

This improved mode only applies when patch friction is enabled, otherwise it has no effect.  
  
The physics engine computes contact points for each pair of colliders that are in contact. From those contacts, the engine produces a set of up to two friction anchor points. With the flag set, the engine distributes the normal force between the friction anchors so that the total amount of friction applied does not exceed the analytical results.
