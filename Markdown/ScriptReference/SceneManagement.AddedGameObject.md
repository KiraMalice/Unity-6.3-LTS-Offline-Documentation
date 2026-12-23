---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.AddedGameObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.AddedGameObject.html"
source_sha256: ecb14121625f4fe11c60bcd18895338245717f48ca56c104e4f4c79b8dbc0dd6
---

# AddedGameObject

class in
UnityEditor.SceneManagement

/

Inherits from:[SceneManagement.PrefabOverride](SceneManagement.PrefabOverride.md)

## Declaration

```csharp

```

### Description

Class with information about a GameObject that has been added as a child under a Prefab instance.

### Properties

| Property | Description |
| --- | --- |
| [instanceGameObject](SceneManagement.AddedGameObject-instanceGameObject.md) | The added GameObject on the Prefab instance. |
| [siblingIndex](SceneManagement.AddedGameObject-siblingIndex.md) | The sibling index of the added GameObject. |

### Public Methods

| Method | Description |
| --- | --- |
| [Apply](SceneManagement.AddedGameObject.Apply.md) | See PrefabOverride.Apply. |
| [GetAssetObject](SceneManagement.AddedGameObject.GetAssetObject.md) | See PrefabOverride.GetAssetObject. |
| [Revert](SceneManagement.AddedGameObject.Revert.md) | See PrefabOverride.Revert. |

### Inherited Members

### Protected Methods

| Method | Description |
| --- | --- |
| [FindApplyTargetAssetObject](SceneManagement.PrefabOverride.FindApplyTargetAssetObject.md) | Finds the object in the Prefab Asset at the given path which will be applied to. |
