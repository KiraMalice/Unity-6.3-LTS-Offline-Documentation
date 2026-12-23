---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ConvertToPrefabInstanceSettings-recordPropertyOverridesOfMatches.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ConvertToPrefabInstanceSettings-recordPropertyOverridesOfMatches.html"
source_sha256: 2ab5b4d0af1ffab7c3d76fb068adcfa08301e4ffa93b4ff305c3a5b2ff6f305e
---

# [ConvertToPrefabInstanceSettings](ConvertToPrefabInstanceSettings.md).recordPropertyOverridesOfMatches

## Declaration

```csharp
public bool recordPropertyOverridesOfMatches;
```

### Description

When a Component or GameObject is matched with objects in the Prefab Asset then existing values can be recorded as overrides on the new Prefab instance if this property is set to true.

If the values from the Prefab Asset is wanted instead then set this property to false.
Additional resources: [componentsNotMatchedBecomesOverride](ConvertToPrefabInstanceSettings-componentsNotMatchedBecomesOverride.md), [gameObjectsNotMatchedBecomesOverride](ConvertToPrefabInstanceSettings-gameObjectsNotMatchedBecomesOverride.md).
