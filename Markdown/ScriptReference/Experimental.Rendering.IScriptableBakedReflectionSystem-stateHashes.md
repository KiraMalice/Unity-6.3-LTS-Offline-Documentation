---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.IScriptableBakedReflectionSystem-stateHashes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.IScriptableBakedReflectionSystem-stateHashes.html"
source_sha256: 70f1dc4add21024176ce0df7425eb2a3191543326644d569c57e577cbe23b0f6
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [IScriptableBakedReflectionSystem](Experimental.Rendering.IScriptableBakedReflectionSystem.md).stateHashes

## Declaration

```csharp
public Hash128[] stateHashes;
```

### Description

The hashes of the current baked state of the ScriptableBakedReflectionSystem.

This hash is used to check whether the baked data has changed and make sure they aren't deleted from the GI Cache. See [IScriptableBakedReflectionSystem](Experimental.Rendering.IScriptableBakedReflectionSystem.md).
