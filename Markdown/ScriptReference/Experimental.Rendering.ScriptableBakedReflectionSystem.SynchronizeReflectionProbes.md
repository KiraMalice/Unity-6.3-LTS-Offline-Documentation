---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.ScriptableBakedReflectionSystem.SynchronizeReflectionProbes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.ScriptableBakedReflectionSystem.SynchronizeReflectionProbes.html"
source_sha256: 17c425c002b66546d3f874853b97e3dfadf7576c129c7697bc8dab859a6f28f2
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [ScriptableBakedReflectionSystem](Experimental.Rendering.ScriptableBakedReflectionSystem.md).SynchronizeReflectionProbes

## Declaration

```csharp
public void SynchronizeReflectionProbes();
```

### Description

Synchronize the baked data with the actual components and rendering settings.

This implementation does nothing.  
  
Override this method in your own implementation to synchronize the baked data with the components in your ScriptableBakedReflectionSystem. See [IScriptableBakedReflectionSystem](Experimental.Rendering.IScriptableBakedReflectionSystem.md).
