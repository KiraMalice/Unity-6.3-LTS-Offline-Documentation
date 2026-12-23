---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ConvertToPrefabInstanceSettings-componentsNotMatchedBecomesOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ConvertToPrefabInstanceSettings-componentsNotMatchedBecomesOverride.html"
source_sha256: 1ef47e6025c7f225ae2e9dacc9f1d3c6b021f95881cc038986aa16aeddeb8f0e
---

# [ConvertToPrefabInstanceSettings](ConvertToPrefabInstanceSettings.md).componentsNotMatchedBecomesOverride

## Declaration

```csharp
public bool componentsNotMatchedBecomesOverride;
```

### Description

If a Component is not matched up then it can become an added Component on the new Prefab instance. This property is only used when used together with [ObjectMatchMode.ByHierarchy](ObjectMatchMode.ByHierarchy.md).

If this property is false then the Component will be deleted if it doesn't match a Component on the PrefabAsset.
Additional resources: [gameObjectsNotMatchedBecomesOverride](ConvertToPrefabInstanceSettings-gameObjectsNotMatchedBecomesOverride.md), [recordPropertyOverridesOfMatches](ConvertToPrefabInstanceSettings-recordPropertyOverridesOfMatches.md).
