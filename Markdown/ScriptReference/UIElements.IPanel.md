---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IPanel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IPanel.html"
source_sha256: c6b05f13c065f1230d6a747fdff52d25f06431cd7d79d16c4037637f83d019b4
---

# IPanel

interface in
UnityEngine.UIElements

## Declaration

```csharp

```

### Description

Interface for classes implementing UI panels.

### Properties

| Property | Description |
| --- | --- |
| [contextType](UIElements.IPanel-contextType.md) | Describes in which context a VisualElement hierarchy is being run. |
| [contextualMenuManager](UIElements.IPanel-contextualMenuManager.md) | The Contextual menu manager for the panel. |
| [dispatcher](UIElements.IPanel-dispatcher.md) | This Panel EventDispatcher. |
| [focusController](UIElements.IPanel-focusController.md) | Return the focus controller for this panel. |
| [isDirty](UIElements.IPanel-isDirty.md) | Checks whether any element within the panel has had any changes to its state since the panel was last rendered. |
| [scaledPixelsPerPoint](UIElements.IPanel-scaledPixelsPerPoint.md) | Gives the current scaled pixels per point value of the panel. |
| [visualTree](UIElements.IPanel-visualTree.md) | Root of the VisualElement hierarchy. |

### Public Methods

| Method | Description |
| --- | --- |
| [Pick](UIElements.IPanel.Pick.md) | Finds the top-most VisualElement overlapping the provided point. |
| [PickAll](UIElements.IPanel.PickAll.md) | Finds all VisualElements overlapping the provided point. |
