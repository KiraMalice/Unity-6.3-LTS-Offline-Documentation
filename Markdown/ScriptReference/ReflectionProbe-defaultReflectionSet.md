---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ReflectionProbe-defaultReflectionSet.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ReflectionProbe-defaultReflectionSet.html"
source_sha256: a5b8cc43553fff096b32aba974f054855a2331adaf2e7ee9bfa5902a9a938ac0
---

# [ReflectionProbe](ReflectionProbe.md).defaultReflectionSet

[Switch to Manual](../Manual/class-ReflectionProbe.md "Go to ReflectionProbe Component in the Manual")

## Declaration

```csharp

```

### Description

Adds a delegate to get notifications when the default specular Cubemap is changed.

This event is now obsolete. You should instead use the defaultReflectionTexture event. Note that mixing this callback and the new defaultReflectionTexture event might cause the event event to be fired multiple times (with the same argument).  
  
Additional resources: ReflectionProbe [defaultReflectionTexture](ReflectionProbe-defaultReflectionTexture.md).
