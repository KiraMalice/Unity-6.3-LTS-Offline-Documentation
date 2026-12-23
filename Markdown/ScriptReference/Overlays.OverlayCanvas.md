---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Overlays.OverlayCanvas.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Overlays.OverlayCanvas.html"
source_sha256: 4614d39d94fe5b22ca720f7b5f1e458427a687b3967eb32e600b0c473e1756c7
---

# OverlayCanvas

class in
UnityEditor.Overlays

  

Implements interfaces:[ISerializationCallbackReceiver](ISerializationCallbackReceiver.md)

## Declaration

```csharp

```

### Description

OverlayCanvas is a container for collections of [Overlay](Overlays.Overlay.md)s.

Every [EditorWindow](EditorWindow.md) has an [OverlayCanvas](Overlays.OverlayCanvas.md), but only windows that opt-in to Overlay support will display Overlays. See [ISupportsOverlays](Overlays.ISupportsOverlays.md) for more information.

### Properties

| Property | Description |
| --- | --- |
| [overlays](Overlays.OverlayCanvas-overlays.md) | The Overlays in this canvas. |
| [overlaysEnabled](Overlays.OverlayCanvas-overlaysEnabled.md) | Returns true if overlays display in the window, or false if overlays are hidden. |

### Public Methods

| Method | Description |
| --- | --- |
| [Add](Overlays.OverlayCanvas.Add.md) | Add an Overlay to this canvas. Added Overlays will be displayed in the associated EditorWindow until they are removed. |
| [OnAfterDeserialize](Overlays.OverlayCanvas.OnAfterDeserialize.md) | Invoked after OverlayCanvas is deserialized. |
| [OnBeforeSerialize](Overlays.OverlayCanvas.OnBeforeSerialize.md) | Invoked before OverlayCanvas will be serialized. This is used to store Overlay layout data. |
| [Remove](Overlays.OverlayCanvas.Remove.md) | Remove an Overlay from this canvas. Removed Overlays are disassociated from OverlayCanvas and the related EditorWindow, but not destroyed. This means you are able to move a single Overlay between multiple windows. |
| [ResetOverlay](Overlays.OverlayCanvas.ResetOverlay.md) | Resets the overlay to its default state. |
| [RestoreOverlay](Overlays.OverlayCanvas.RestoreOverlay.md) | Restores Overlay state according to the data parameter. |
| [ShowPopup](Overlays.OverlayCanvas.ShowPopup.md) | Displays an overlay as a pop-up in a EditorWindow. |
| [ShowPopupAtMouse](Overlays.OverlayCanvas.ShowPopupAtMouse.md) | Displays an overlay as a pop-up in a EditorWindow at the mouse position. |
