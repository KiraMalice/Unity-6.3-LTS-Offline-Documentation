---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Burst.BurstAuthorizedExternalMethodAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Burst.BurstAuthorizedExternalMethodAttribute.html"
source_sha256: db0ae52f40543aa8bd28ad76e1877d6106c82de8392616f62791c64c8691c5e3
---

# BurstAuthorizedExternalMethodAttribute

class in
Unity.Burst

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

The BurstAuthorizedExternalMethod attribute lets you mark a function as being authorized for Burst to call from within a static constructor.

Normally, Burst will not call into an external method while in a static constructor, because the static constructor may be called multiple times
and there is no guarantee that any particular external function is "pure" (has no side effects when called twice). The BurstAuthorizedExternalMethod
signifies that a function is "pure," in the sense that the end result of calling it multiple times, is the same as if you had called it only once.
This indicates that it is safe for Burst to call from a static constructor.
