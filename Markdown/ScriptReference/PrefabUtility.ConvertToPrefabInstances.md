---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.ConvertToPrefabInstances.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.ConvertToPrefabInstances.html"
source_sha256: 661535326fb2449b9627b94e17da9195f7187afa6eafb9d60339ffab8fc38091
---

# [PrefabUtility](PrefabUtility.md).ConvertToPrefabInstances

## Declaration

```csharp
public static void ConvertToPrefabInstances(GameObject[] plainGameObjects,
GameObject prefabAssetRoot,
ConvertToPrefabInstanceSettings settings,
InteractionMode mode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| plainGameObjects | The array of GameObjects that will be converted to Prefab instances. |
| prefabAssetRoot | The Prefab Asset used to create the Prefab instances from. |
| settings | Settings to control the conversion. |
| mode | Using UserAction will record undo and show dialogs if needed. |

### Description

Convert an array of GameObjects to Prefab instances of the given Prefab Asset.

This function is similar to the [ConvertToPrefabInstance](PrefabUtility.ConvertToPrefabInstance.md) method, except it will perform the operation on each of the GameObjects in the input.
