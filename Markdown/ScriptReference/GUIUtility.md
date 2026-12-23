---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIUtility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIUtility.html"
source_sha256: ae0807e580710696125d79f9475f0b4448e27a7b41f3707d7ecaa47def47c1e5
---

# GUIUtility

class in
UnityEngine

/

Implemented in:[UnityEngine.IMGUIModule](UnityEngine.IMGUIModule.md)

## Declaration

```csharp

```

### Description

Utility class for making new GUI controls.

Unless you are creating your own GUI controls from scratch, you should not use these functions.

### Static Properties

| Property | Description |
| --- | --- |
| [hasModalWindow](GUIUtility-hasModalWindow.md) | A global property, which is true if a ModalWindow is being displayed, false otherwise. |
| [hotControl](GUIUtility-hotControl.md) | The controlID of the current hot control. |
| [keyboardControl](GUIUtility-keyboardControl.md) | The controlID of the control that has keyboard focus. |
| [systemCopyBuffer](GUIUtility-systemCopyBuffer.md) | Get access to the system-wide clipboard. |

### Static Methods

| Method | Description |
| --- | --- |
| [AlignRectToDevice](GUIUtility.AlignRectToDevice.md) | Align a local space rectangle to the pixel grid. |
| [ExitGUI](GUIUtility.ExitGUI.md) | Puts the GUI in a state that will prevent all subsequent immediate mode GUI functions from evaluating for the remainder of the GUI loop by throwing an ExitGUIException. |
| [GetControlID](GUIUtility.GetControlID.md) | Get a unique ID for a control. |
| [GetStateObject](GUIUtility.GetStateObject.md) | Get a state object from a controlID. |
| [GUIToScreenPoint](GUIUtility.GUIToScreenPoint.md) | Convert a point from GUI position to screen space. |
| [GUIToScreenRect](GUIUtility.GUIToScreenRect.md) | Convert a rect from GUI position to screen space. |
| [QueryStateObject](GUIUtility.QueryStateObject.md) | Get an existing state object from a controlID. |
| [RotateAroundPivot](GUIUtility.RotateAroundPivot.md) | Helper function to rotate the GUI around a point. |
| [ScaleAroundPivot](GUIUtility.ScaleAroundPivot.md) | Helper function to scale the GUI around a point. |
| [ScreenToGUIPoint](GUIUtility.ScreenToGUIPoint.md) | Convert a point from screen space to GUI position. |
| [ScreenToGUIRect](GUIUtility.ScreenToGUIRect.md) | Convert a rect from screen space to GUI position. |
