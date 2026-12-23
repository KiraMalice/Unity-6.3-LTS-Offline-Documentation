---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.ConvertToPrefabInstance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.ConvertToPrefabInstance.html"
source_sha256: 19005d2f07c0cb3a8e96a5d63f6d5836289f8a8206084150c94f448ddad5ef81
---

# [PrefabUtility](PrefabUtility.md).ConvertToPrefabInstance

## Declaration

```csharp
public static void ConvertToPrefabInstance(GameObject plainGameObject,
GameObject prefabAssetRoot,
ConvertToPrefabInstanceSettings settings,
InteractionMode mode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| plainGameObject | The GameObject that will be converted to a Prefab instance. |
| prefabAssetRoot | The Prefab Asset used to create the Prefab instance from. |
| settings | Settings to control the conversion. |
| mode | Using UserAction will record undo and show dialogs if needed. |

### Description

Convert the plain GameObject to a Prefab instance using the provided Prefab Asset root object.

This function will keep the root GameObject position, rotation and scale in the Scene but merge the contents from the new Prefab Asset. When using [ObjectMatchMode.ByName](ObjectMatchMode.ByName.md) object matching is performed. When a match is found references to this object will survive the conversion. Note that matching cannot be performed for GameObjects with duplicate names in each of the input GameObject hierarchies.  
  
Additional resources: [ConvertToPrefabInstances](PrefabUtility.ConvertToPrefabInstances.md), [ReplacePrefabAssetOfPrefabInstance](PrefabUtility.ReplacePrefabAssetOfPrefabInstance.md).
