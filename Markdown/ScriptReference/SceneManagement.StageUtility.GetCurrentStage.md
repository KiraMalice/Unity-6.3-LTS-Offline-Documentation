---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.StageUtility.GetCurrentStage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.StageUtility.GetCurrentStage.html"
source_sha256: d0120be56cf0fd40addad5d1b6cd6940626c26d92071f19b5b10361fe0c5ee18
---

# [StageUtility](SceneManagement.StageUtility.md).GetCurrentStage

## Declaration

```csharp
public static SceneManagement.Stage GetCurrentStage();
```

### Returns

**Stage**
The current Stage that is currently being rendered in the Scene view and shown in the Hierarchy.

### Description

The current Stage can either be the [MainStage](SceneManagement.MainStage.md) or any other opened [Stage](SceneManagement.Stage.md), visualized in the Scene view as the last breadcrumb in the breadcrumb bar.

Additional resources: [StageUtility.GetMainStage](SceneManagement.StageUtility.GetMainStage.md), [StageUtility.GetStage](SceneManagement.StageUtility.GetStage.md).
