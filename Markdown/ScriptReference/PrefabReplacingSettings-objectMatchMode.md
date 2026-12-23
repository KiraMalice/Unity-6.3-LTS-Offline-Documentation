---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabReplacingSettings-objectMatchMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabReplacingSettings-objectMatchMode.html"
source_sha256: 03dd0fe7cded6c1179efb1e9fca38223fdd802456c6293cb8160fe4c0ae33b77
---

# [PrefabReplacingSettings](PrefabReplacingSettings.md).objectMatchMode

## Declaration

```csharp
public ObjectMatchMode objectMatchMode;
```

### Description

Use this property to control if GameObjects and Components should be matched up when replacing the Prefab Asset of an Prefab instance.

Using [ObjectMatchMode.ByName](ObjectMatchMode.ByName.md) will retain references and added objects if names match up. Note that the hierarchy of GameObjects are ignored and only the GameObject name is used for matching. Only if a GameObject have the same name and Transform type is found in both the new Prefab Asset and in the Prefab instance then they are matched up. Components have their GameObject name prefixed to their type name for the final name matching. If the name is found more than once in the Prefab Asset or in the instance then the match cannot be performed; the name must be unique in each GameObject hierarchy.
