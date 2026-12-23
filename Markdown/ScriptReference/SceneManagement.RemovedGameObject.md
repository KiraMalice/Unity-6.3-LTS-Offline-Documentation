---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.RemovedGameObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.RemovedGameObject.html"
source_sha256: 370242ed8e18bb62360a76bb1e07c8d1b27b266549cd4ba13d0633b5a3fbd304
---

# RemovedGameObject

class in
UnityEditor.SceneManagement

/

Inherits from:[SceneManagement.PrefabOverride](SceneManagement.PrefabOverride.md)

## Declaration

```csharp

```

### Description

Class with information about a GameObject that has been removed from a Prefab instance.

Additional resources: [PrefabUtility.ApplyRemovedGameObject](PrefabUtility.ApplyRemovedGameObject.md), [PrefabUtility.RevertRemovedGameObject](PrefabUtility.RevertRemovedGameObject.md), [PrefabUtility.GetRemovedGameObjects](PrefabUtility.GetRemovedGameObjects.md).

### Properties

| Property | Description |
| --- | --- |
| [assetGameObject](SceneManagement.RemovedGameObject-assetGameObject.md) | The GameObject in the Prefab Asset that has been removed in the Prefab instance. |
| [parentOfRemovedGameObjectInInstance](SceneManagement.RemovedGameObject-parentOfRemovedGameObjectInInstance.md) | The parent of the removed GameObject in the instance. |

### Public Methods

| Method | Description |
| --- | --- |
| [Apply](SceneManagement.RemovedGameObject.Apply.md) | See: PrefabOverride.Apply. |
| [GetAssetObject](SceneManagement.RemovedGameObject.GetAssetObject.md) | See PrefabOverride.GetAssetObject. |
| [Revert](SceneManagement.RemovedGameObject.Revert.md) | Restore the removed GameObject to the Prefab instance. See PrefabOverride.Revert. |

### Inherited Members

### Protected Methods

| Method | Description |
| --- | --- |
| [FindApplyTargetAssetObject](SceneManagement.PrefabOverride.FindApplyTargetAssetObject.md) | Finds the object in the Prefab Asset at the given path which will be applied to. |
