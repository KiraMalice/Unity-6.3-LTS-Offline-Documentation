---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ChangeGameObjectParentEventArgs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ChangeGameObjectParentEventArgs.html"
source_sha256: cc036a7860c7b62432e7a46f164596ad3ff8ea7e03b0e90c996384f10d128fed
---

# ChangeGameObjectParentEventArgs

struct in
UnityEditor

## Declaration

```csharp

```

### Description

A change of this type indicates that the parent of a [GameObject](GameObject.md) has changed. This happens when [Undo.SetTransformParent](Undo.SetTransformParent.md) or [SceneManager.MoveGameObjectToScene](SceneManagement.SceneManager.MoveGameObjectToScene.md) is used.

### Properties

| Property | Description |
| --- | --- |
| [instanceId](ChangeGameObjectParentEventArgs-instanceId.md) | The instance ID of the GameObject whose parent changed. Note that this is not the instance ID of the Transform component. |
| [newParentInstanceId](ChangeGameObjectParentEventArgs-newParentInstanceId.md) | The instance ID of the GameObject that is the new parent of the target. Note that this is not the instance ID of its Transform. |
| [newScene](ChangeGameObjectParentEventArgs-newScene.md) | The Scene containing the new parent. This is useful to detect whether a GameObject was moved to another scene or moved to the root of a scene. |
| [previousParentInstanceId](ChangeGameObjectParentEventArgs-previousParentInstanceId.md) | The instance ID of the GameObject that was the previous parent of the target. Note that this is not the instance ID of its Transform. |
| [previousScene](ChangeGameObjectParentEventArgs-previousScene.md) | The scene containing the previous parent. This is useful to detect whether a GameObject was moved to another scene. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ChangeGameObjectParentEventArgs](ChangeGameObjectParentEventArgs-ctor.md) | Constructs a new instance. |
