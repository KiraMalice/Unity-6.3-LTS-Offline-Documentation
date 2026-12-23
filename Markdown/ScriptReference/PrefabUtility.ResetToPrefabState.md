---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.ResetToPrefabState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.ResetToPrefabState.html"
source_sha256: ee95099da714cf53ce2fdf1c49451bd26f3062d203f4bcd8cb00853c7a2520a5
---

**Method group is Obsolete**

# [PrefabUtility](PrefabUtility.md).ResetToPrefabState

## Declaration

```csharp
Obsolete 


public static bool ResetToPrefabState(Object obj);
```

### Description

Resets the properties of the component or game object to the parent Prefab state.

All overrides will be cleared. However the transform.position and rotation of a root game object in a Prefab instance
will never be cleared.
