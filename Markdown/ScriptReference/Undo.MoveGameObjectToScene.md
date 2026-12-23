---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Undo.MoveGameObjectToScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Undo.MoveGameObjectToScene.html"
source_sha256: 8a2baf0cec74afe238f77bd21fae4d6df2aa4f1668aa0d1811e7efb21a857340
---

# [Undo](Undo.md).MoveGameObjectToScene

## Declaration

```csharp
public static void MoveGameObjectToScene(GameObject go,
SceneManagement.Scene scene,
string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| go | GameObject to move. |
| scene | Scene to move the GameObject into. |
| name | Name of the undo action. |

### Description

Move a GameObject from its current Scene to a new Scene.
It is required that the GameObject is at the root of its current Scene.
