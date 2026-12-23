---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.SceneCullingMasks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.SceneCullingMasks.html"
source_sha256: 0a431455e8b40b59f2ada15f874aa191be2781d20d61988ec54ebc7e84e28825
---

# SceneCullingMasks

class in
UnityEditor.SceneManagement

## Declaration

```csharp

```

### Description

Masks that control what kind of Scene views and Game views Unity should render a GameObject in.

You can set masks on Scenes via [EditorSceneManager.SetSceneCullingMask](SceneManagement.EditorSceneManager.SetSceneCullingMask.md) and on render batches via [BatchRendererGroup.AddBatch](Rendering.BatchRendererGroup.AddBatch.md).

### Static Properties

| Property | Description |
| --- | --- |
| [DefaultSceneCullingMask](SceneManagement.SceneCullingMasks.DefaultSceneCullingMask.md) | Specifies the default culling mask for a Scene. Use the bits from this Scene culling mask for objects that you want to render in both in the Game view and the Scene view. |
| [GameViewObjects](SceneManagement.SceneCullingMasks.GameViewObjects.md) | The bits from this mask specify GameObjects that Unity should render in Game view. |
| [MainStageSceneViewObjects](SceneManagement.SceneCullingMasks.MainStageSceneViewObjects.md) | The bits from this mask specify GameObjects that Unity should render in Scene views showing the main stage. |
