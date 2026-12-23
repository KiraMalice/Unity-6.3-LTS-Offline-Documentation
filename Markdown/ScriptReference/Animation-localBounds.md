---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animation-localBounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animation-localBounds.html"
source_sha256: 44c2e5039e0e2d486777c7be0a73a62acaf210ad4101d3f7a6398ae6299e09d6
---

# [Animation](Animation.md).localBounds

[Switch to Manual](../Manual/class-Animation.md "Go to Animation Component in the Manual")

## Declaration

```csharp
public Bounds localBounds;
```

### Description

AABB of this Animation animation component in local space.

By default it is computed based on animation states (i.e. attached animation clips), unless user overrides it by setting value to localBounds.
