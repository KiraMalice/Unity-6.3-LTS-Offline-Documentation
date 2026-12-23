---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.ReplacePrefabAssetOfPrefabInstances.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.ReplacePrefabAssetOfPrefabInstances.html"
source_sha256: 0bcb366901d0cd29d311913b6630940bf5839854157161940ed6f00bd28e785e
---

# [PrefabUtility](PrefabUtility.md).ReplacePrefabAssetOfPrefabInstances

## Declaration

```csharp
public static void ReplacePrefabAssetOfPrefabInstances(GameObject[] prefabInstanceRoots,
GameObject prefabAssetRoot,
InteractionMode mode);
```

## Declaration

```csharp
public static void ReplacePrefabAssetOfPrefabInstances(GameObject[] prefabInstanceRoots,
GameObject prefabAssetRoot,
PrefabReplacingSettings settings,
InteractionMode mode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| prefabInstanceRoots | The Prefab instance roots that will have their Prefab Asset replaced. |
| prefabAssetRoot | The new Prefab Asset used for the Prefab instances. |
| mode | The interaction mode used. |
| settings | The settings used to control the details of the replacements. |

### Description

Replace the Prefab Asset for an array of Prefab instances that exists in Scenes or for nested Prefab instances inside another Prefab.

This function is similar to the [ReplacePrefabAssetOfPrefabInstance](PrefabUtility.ReplacePrefabAssetOfPrefabInstance.md) method, except it will perform the operation on each of the Prefab instances in the input.
