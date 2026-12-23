---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ConvertToPrefabInstanceSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ConvertToPrefabInstanceSettings.html"
source_sha256: 5612b12dc059e1f9225406710ca2cf8a2181a710a761ba0f54b6e440b1be8234
---

# ConvertToPrefabInstanceSettings

class in
UnityEditor

## Declaration

```csharp

```

### Description

Settings controlling the behavior of [PrefabUtility.ConvertToPrefabInstance](PrefabUtility.ConvertToPrefabInstance.md).

### Properties

| Property | Description |
| --- | --- |
| [changeRootNameToAssetName](ConvertToPrefabInstanceSettings-changeRootNameToAssetName.md) | Change the name of the root GameObject to match the name of the Prefab Asset used when converting. |
| [componentsNotMatchedBecomesOverride](ConvertToPrefabInstanceSettings-componentsNotMatchedBecomesOverride.md) | If a Component is not matched up then it can become an added Component on the new Prefab instance. This property is only used when used together with ObjectMatchMode.ByHierarchy. |
| [gameObjectsNotMatchedBecomesOverride](ConvertToPrefabInstanceSettings-gameObjectsNotMatchedBecomesOverride.md) | If a GameObject is not matched up then it can become an added GameObject on the new Prefab instance. This property is only used when used together with ObjectMatchMode.ByHierarchy. |
| [logInfo](ConvertToPrefabInstanceSettings-logInfo.md) | Enables logging to the console with information about which objects were matched when converting a plain GameObject to a Prefab instance. |
| [objectMatchMode](ConvertToPrefabInstanceSettings-objectMatchMode.md) | Use this property to control how GameObjects and Components are matched up or not when converting a plain GameObject to a Prefab instance. |
| [recordPropertyOverridesOfMatches](ConvertToPrefabInstanceSettings-recordPropertyOverridesOfMatches.md) | When a Component or GameObject is matched with objects in the Prefab Asset then existing values can be recorded as overrides on the new Prefab instance if this property is set to true. |
