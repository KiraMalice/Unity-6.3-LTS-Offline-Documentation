---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Overlays.IMGUIOverlay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Overlays.IMGUIOverlay.html"
source_sha256: 6ee690f2c8d9079d06f903a8988011b09effe1b36c1acc43394d8239dfc7c02d
---

# IMGUIOverlay

class in
UnityEditor.Overlays

/

Inherits from:[Overlays.Overlay](Overlays.Overlay.md)

## Declaration

```csharp

```

### Description

IMGUIOverlay is an implementation of [Overlay](Overlays.Overlay.md) that provides a [IMGUIContainer](UIElements.IMGUIContainer.md).

Inherit IMGUIOverlay to author [Overlay](Overlays.Overlay.md) elements implemented using the legacy IMGUI controls.

### Public Methods

| Method | Description |
| --- | --- |
| [CreatePanelContent](Overlays.IMGUIOverlay.CreatePanelContent.md) | CreatePanelContent is invoked by the OverlayCanvas when this Overlay is shown. |
| [OnGUI](Overlays.IMGUIOverlay.OnGUI.md) | Implement IMGUI controls and logic in this method. |

### Inherited Members

### Static Properties

| Property | Description |
| --- | --- |
| [ussClassName](Overlays.Overlay-ussClassName.md) | USS class name of elements of this type. |

### Properties

| Property | Description |
| --- | --- |
| [collapsed](Overlays.Overlay-collapsed.md) | Defines whether the overlay is in collapsed form. |
| [collapsedIcon](Overlays.Overlay-collapsedIcon.md) | Defines a custom icon to use when that overlay is in collapsed form. |
| [containerWindow](Overlays.Overlay-containerWindow.md) | EditorWindow the overlay is contained within. |
| [defaultSize](Overlays.Overlay-defaultSize.md) | Set defaultSize to define the size of an Overlay when it hasn't been resized by the user. |
| [displayed](Overlays.Overlay-displayed.md) | Shows or hides the overlay. |
| [displayName](Overlays.Overlay-displayName.md) | Name of overlay used as title. |
| [floating](Overlays.Overlay-floating.md) | Returns true if overlay is floating, returns false if overlay is docked in a corner or in a toolbar. |
| [floatingPosition](Overlays.Overlay-floatingPosition.md) | Local position of closest overlay corner to closest dockposition when floating. |
| [id](Overlays.Overlay-id.md) | Overlay unique ID. |
| [isInToolbar](Overlays.Overlay-isInToolbar.md) | Returns true if overlay is docked in a toolbar. |
| [layout](Overlays.Overlay-layout.md) | The preferred layout for the Overlay. |
| [maxSize](Overlays.Overlay-maxSize.md) | Maximum size of the Overlay. |
| [minSize](Overlays.Overlay-minSize.md) | Minimum size of the Overlay. |
| [rootVisualElement](Overlays.Overlay-rootVisualElement.md) | The root VisualElement. |
| [size](Overlays.Overlay-size.md) | Size of the Overlay. |

### Public Methods

| Method | Description |
| --- | --- |
| [Close](Overlays.Overlay.Close.md) | Remove the Overlay from its OverlayCanvas. |
| [CreateContent](Overlays.Overlay.CreateContent.md) | Creates a new VisualElement containing the contents of this Overlay. |
| [OnCreated](Overlays.Overlay.OnCreated.md) | OnCreated is invoked when an Overlay is instantiated in an Overlay Canvas. |
| [OnWillBeDestroyed](Overlays.Overlay.OnWillBeDestroyed.md) | Called when an Overlay is about to be destroyed. |
| [RefreshPopup](Overlays.Overlay.RefreshPopup.md) | Resize the OverlayPopup to fit the content. |
| [Undock](Overlays.Overlay.Undock.md) | If this Overlay is currently in a toolbar, it will be removed and return to a floating state. |

### Events

| Event | Description |
| --- | --- |
| [collapsedChanged](Overlays.Overlay-collapsedChanged.md) | Invoked when Overlay.collapsed value is changed. |
| [displayedChanged](Overlays.Overlay-displayedChanged.md) | This callback is invoked when the Overlay.displayed value has been changed. |
| [floatingChanged](Overlays.Overlay-floatingChanged.md) | Called when the value of floating has changed. |
| [floatingPositionChanged](Overlays.Overlay-floatingPositionChanged.md) | This event is invoked when Overlay.floatingPosition is changed. |
| [layoutChanged](Overlays.Overlay-layoutChanged.md) | Subscribe to this event to be notified when the Overlay.Layout property is modified. |
