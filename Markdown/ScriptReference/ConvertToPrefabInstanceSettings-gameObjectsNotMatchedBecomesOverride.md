---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ConvertToPrefabInstanceSettings-gameObjectsNotMatchedBecomesOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ConvertToPrefabInstanceSettings-gameObjectsNotMatchedBecomesOverride.html"
source_sha256: 2470c5c81ed7d06f125f745f966cd0cf4745e7fadff714f7ce510d686e8aabcb
---

# [ConvertToPrefabInstanceSettings](ConvertToPrefabInstanceSettings.md).gameObjectsNotMatchedBecomesOverride

## Declaration

```csharp
public bool gameObjectsNotMatchedBecomesOverride;
```

### Description

If a GameObject is not matched up then it can become an added GameObject on the new Prefab instance. This property is only used when used together with [ObjectMatchMode.ByHierarchy](ObjectMatchMode.ByHierarchy.md).

If this property is false then the GameObject will be deleted if it doesn't match a GameObject on the PrefabAsset.
Additional resources: [componentsNotMatchedBecomesOverride](ConvertToPrefabInstanceSettings-componentsNotMatchedBecomesOverride.md), [recordPropertyOverridesOfMatches](ConvertToPrefabInstanceSettings-recordPropertyOverridesOfMatches.md).
