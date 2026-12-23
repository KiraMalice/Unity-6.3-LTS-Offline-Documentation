---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ChangeGameObjectParentEventArgs-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ChangeGameObjectParentEventArgs-ctor.html"
source_sha256: a754dcc5a999e302feaf9f2a60c8d9f379ce2e38daebc1d527022276f6d30040
---

# ChangeGameObjectParentEventArgs Constructor

## Declaration

```csharp
public ChangeGameObjectParentEventArgs(int instanceId,
SceneManagement.Scene previousScene,
int previousParentInstanceId,
SceneManagement.Scene newScene,
int newParentInstanceId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceId | The instance ID of the [GameObject](GameObject.md) whose parent changed. Note that this is not the instance ID of the [Transform](Transform.md) component. |
| previousScene | The scene containing the previous parent. This is useful to detect whether a [GameObject](GameObject.md) was moved to another scene. |
| previousParentInstanceId | The instance ID of the [GameObject](GameObject.md) that was the previous parent of the target. Note that this is not the instance ID of its [Transform](Transform.md). |
| newScene | The [Scene](SceneManagement.Scene.md) containing the new parent. This is useful to detect whether a [GameObject](GameObject.md) was moved to another scene or moved to the root of a scene. |
| newParentInstanceId | The instance ID of the [GameObject](GameObject.md) that is the new parent of the target. Note that this is not the instance ID of its [Transform](Transform.md). |

### Description

Constructs a new instance.
