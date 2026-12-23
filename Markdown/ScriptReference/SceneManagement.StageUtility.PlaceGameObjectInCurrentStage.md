---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.StageUtility.PlaceGameObjectInCurrentStage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.StageUtility.PlaceGameObjectInCurrentStage.html"
source_sha256: 92f54677091f2f0b0da67bd8efd0ff6e96d4063a192d3514a727acea7ea60452
---

# [StageUtility](SceneManagement.StageUtility.md).PlaceGameObjectInCurrentStage

## Declaration

```csharp
public static void PlaceGameObjectInCurrentStage(GameObject gameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | The GameObject to be placed in the current stage. |

### Description

Place the given GameObject in the current stage being edited.

When creating new GameObjects, they are always placed in the main stage to begin with. This is because the GameObject constructor doesn’t know if it’s called by game logic which should always place objects in the main stage which is the game, or by editor logic which should normally place objects in the current stage being edited.  
  
Call this method whenever you have created objects from editor tooling, and the objects should appear in the current stage being edited.
