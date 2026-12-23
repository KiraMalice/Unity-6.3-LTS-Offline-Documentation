---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.RepeatButton.SetAction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.RepeatButton.SetAction.html"
source_sha256: 351e2bb8c68eee2d729934083f12c4908582b1d350038759bc4ad14a13bde864
---

# [RepeatButton](UIElements.RepeatButton.md).SetAction

## Declaration

```csharp
public void SetAction(Unity.Android.Gradle.Manifest.Action clickEvent,
long delay,
long interval);
```

### Parameters

| Parameter | Description |
| --- | --- |
| clickEvent | The action to execute. |
| delay | The initial delay before the action is executed for the first time. Value is defined in milliseconds. |
| interval | The interval between each execution of the action. Value is defined in milliseconds. |

### Description

Set the action that should be executed when the button is pressed.
