---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.SceneManager.MoveGameObjectsToScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.SceneManager.MoveGameObjectsToScene.html"
source_sha256: 8ef026b4235d8e07676b7ca97dd52700503ab85930e9ad76003041d1cd4c76b5
---

# [SceneManager](SceneManagement.SceneManager.md).MoveGameObjectsToScene

## Declaration

```csharp
Obsolete 


public static void MoveGameObjectsToScene(NativeArray<int> instanceIDs,
SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceIDs | GameObjects by instance ID to move. |
| scene | Scene to move into. |

### Description

Move multiple GameObjects, represented by a NativeArray of instance IDs, from their current Scene to a new Scene.

You can only move root GameObjects from one Scene to another. This means the GameObject to move must not be a child of any other GameObject in its Scene.
This only works on GameObjects being moved to a Scene that is already loaded (additive).
If you want to load single Scenes, make sure to use DontDestroyOnLoad on the GameObject you would like to move to a new Scene, otherwise Unity deletes it when it loads a new Scene.
