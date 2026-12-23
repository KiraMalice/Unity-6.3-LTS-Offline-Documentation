---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.RemovedComponent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.RemovedComponent.html"
source_sha256: 443e5337ba9311a69dd18e8a567d11fb37dc49328d8bc41975a13083a7b62e33
---

# RemovedComponent

class in
UnityEditor.SceneManagement

/

Inherits from:[SceneManagement.PrefabOverride](SceneManagement.PrefabOverride.md)

## Declaration

```csharp

```

### Description

Class with information about a component that has been removed from a Prefab instance.

### Properties

| Property | Description |
| --- | --- |
| [assetComponent](SceneManagement.RemovedComponent-assetComponent.md) | The components on the Prefab Asset which has been removed on the Prefab instance. |
| [containingInstanceGameObject](SceneManagement.RemovedComponent-containingInstanceGameObject.md) | The GameObject on the Prefab instance that the component has been removed from. |

### Public Methods

| Method | Description |
| --- | --- |
| [Apply](SceneManagement.RemovedComponent.Apply.md) | See PrefabOverride.Apply. |
| [GetAssetObject](SceneManagement.RemovedComponent.GetAssetObject.md) | See PrefabOverride.GetAssetObject. |
| [Revert](SceneManagement.RemovedComponent.Revert.md) | See PrefabOverride.Revert. |

### Inherited Members

### Protected Methods

| Method | Description |
| --- | --- |
| [FindApplyTargetAssetObject](SceneManagement.PrefabOverride.FindApplyTargetAssetObject.md) | Finds the object in the Prefab Asset at the given path which will be applied to. |
