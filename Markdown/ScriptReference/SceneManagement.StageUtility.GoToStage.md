---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.StageUtility.GoToStage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.StageUtility.GoToStage.html"
source_sha256: d3ce21fb291d524e7f192695161e6d01c84d3ba899b2dcd55a8038d88e681b27
---

# [StageUtility](SceneManagement.StageUtility.md).GoToStage

## Declaration

```csharp
public static void GoToStage(SceneManagement.Stage stage,
bool setAsFirstItemAfterMainStage);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stage | The stage to navigate to. |
| setAsFirstItemAfterMainStage | When set to true, the new stage replaces existing stages in the breadcrumbs, apart from the main stage. |

### Description

Navigates the Editor to the specified stage.

The specified stage can be a new stage, or an existing stage that is already open and part of the stage breadcrumbs in the Scene view.
