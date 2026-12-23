---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication.LockReloadAssemblies.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication.LockReloadAssemblies.html"
source_sha256: 3e343950682a3849a3ed02eeb38dace1b0bd205f7ea8a4f01dc12688b004704d
---

# [EditorApplication](EditorApplication.md).LockReloadAssemblies

## Declaration

```csharp
public static void LockReloadAssemblies();
```

### Description

Prevents loading of assemblies when it is inconvenient.

For example during drag operations you might want to prevent assembly reloading to not lose state during the drag.
Each LockReloadAssemblies must be matched by UnlockReloadAssemblies, otherwise scripts will never unload.
Unity automatically prevents reloading during mouse down.  
  
Additional resources: [EditorApplication.UnlockReloadAssemblies](EditorApplication.UnlockReloadAssemblies.md).
