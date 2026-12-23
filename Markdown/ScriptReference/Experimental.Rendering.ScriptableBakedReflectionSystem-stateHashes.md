---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.ScriptableBakedReflectionSystem-stateHashes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.ScriptableBakedReflectionSystem-stateHashes.html"
source_sha256: 2a97e8031a0c5f341382178cdce174c46fbc11f8dad7b5b3210574a1043909af
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [ScriptableBakedReflectionSystem](Experimental.Rendering.ScriptableBakedReflectionSystem.md).stateHashes

## Declaration

```csharp
public Hash128[] stateHashes;
```

### Description

The hashes of the current baked state of the ScriptableBakedReflectionSystem.

An array of Hash128 values representing the files to keep in the GI Cache.  
  
Set this property in your implementation at the end of the baking process. See [IScriptableBakedReflectionSystem](Experimental.Rendering.IScriptableBakedReflectionSystem.md).
