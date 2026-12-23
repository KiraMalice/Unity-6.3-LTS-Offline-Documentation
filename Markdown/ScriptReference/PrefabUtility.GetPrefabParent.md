---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.GetPrefabParent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.GetPrefabParent.html"
source_sha256: 0c19aa8d234f84b075a89f2efde31170695439a033e16deea54f64079a336e39
---

**Method group is Obsolete**

# [PrefabUtility](PrefabUtility.md).GetPrefabParent

## Declaration

```csharp
Obsolete 


public static Object GetPrefabParent(Object obj);
```

### Description

Returns the parent asset object of `source`, or null if it can't be found.

Use this function to get a Prefab Asset object the `source` was instantiated from.
This also returns the Prefab parent if the Prefab has become disconnected, which can then be used to reconnect the Prefab.
