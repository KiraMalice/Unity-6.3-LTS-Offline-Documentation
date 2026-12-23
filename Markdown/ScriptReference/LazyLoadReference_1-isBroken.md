---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LazyLoadReference_1-isBroken.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LazyLoadReference_1-isBroken.html"
source_sha256: dcbecc703d30d55c5e51ca838f9979eeda3d7c22a6f018937a0ffc046e005dea
---

# [LazyLoadReference<T0>](LazyLoadReference_1.md).isBroken

## Declaration

```csharp
public bool isBroken;
```

### Description

Convenience property that checks whether the reference is broken: refers to an object that is either not available or not loadable.

This attempts to load the referenced object if the object is not already loaded.
