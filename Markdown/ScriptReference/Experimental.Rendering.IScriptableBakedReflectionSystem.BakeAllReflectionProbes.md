---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.IScriptableBakedReflectionSystem.BakeAllReflectionProbes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.IScriptableBakedReflectionSystem.BakeAllReflectionProbes.html"
source_sha256: 963cb299cb0664dc6e5e4c0e749537db552ce4d362b2f7cd6eb6f9a5bd55fb74
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [IScriptableBakedReflectionSystem](Experimental.Rendering.IScriptableBakedReflectionSystem.md).BakeAllReflectionProbes

## Declaration

```csharp
public bool BakeAllReflectionProbes();
```

### Returns

**bool**
Returns true when the reflection probe baking process completed successfully. Returns false when the baking did not complete - for example if the current scene has never been saved.

### Description

Implement this method to bake all of the loaded reflection probes.
