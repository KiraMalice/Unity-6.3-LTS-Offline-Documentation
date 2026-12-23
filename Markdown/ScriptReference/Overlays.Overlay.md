---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Overlays.Overlay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Overlays.Overlay.html"
source_sha256: d4b690c0a38418dbf51c925ac0a8b039aa16a62d2c21e4b32c6563db142b1153
---

# Overlay

class in
UnityEditor.Overlays

## Declaration

```csharp

```

### Description

Overlays are persistent and customizable panels and toolbars that are available within Editor Windows. Use Overlays to expose actions and tool options in a convenient and user-controllable way.

This is the base class that all overlays inherit from. To create an overlay, return a UnityEngine.UIElements.VisualElement.  
  
The simplest way to display an overlay is to use [OverlayAttribute](Overlays.OverlayAttribute.md) and register a target [EditorWindow](EditorWindow.md).

```csharp
using UnityEditor;
using UnityEditor.Overlays;
using UnityEngine.UIElements;

// Specifying `OverlayAttribute.editorWindowType` tells the OverlayCanvas to always show this Overlay in the menu.
[Overlay(typeof(SceneView), "Selection Count")]
class SelectionCount : Overlay
{
    Label m_Label;

    public override VisualElement CreatePanelContent()
    {
        Selection.selectionChanged += () =>
        {
            if (m_Label != null)
                m_Label.text = $"Selection Count {Selection.count}";
        };

        return m_Label = new Label($"Selection Count {Selection.count}");
    }
}
```

Overlays can be used in any [EditorWindow](EditorWindow.md) that implements [ISupportsOverlays](Overlays.ISupportsOverlays.md). You can use [OverlayCanvas.Add](Overlays.OverlayCanvas.Add.md) and [OverlayCanvas.Remove](Overlays.OverlayCanvas.Remove.md) to add and remove overlays from the Overlays menu.

```csharp
using System;
using UnityEditor;
using UnityEditor.Overlays;
using UnityEngine;
using UnityEngine.UIElements;

public class OverlayWindowExample : EditorWindow, ISupportsOverlays
{
    bool m_ShowOverlay;
    InstanceOverlay m_Overlay;

    // InstanceOverlay is not registered as a persistent overlay, and it must be instantiated through code. In contrast,
    // PersistentOverlay is registered with a target window type and will be available at any time.
    // All OverlayAttribute properties are optional. Here, we specify that when this overlay is added to a window for the
    // first time, so it is visible by default. If defaultDisplay is set to it's default value of false, the
    // Overlay will be available in the Overlay Menu when added to a window, but not visible.
    [Overlay(defaultDisplay = true)]
    class InstanceOverlay : Overlay
    {
        OverlayWindowExample m_Window;
        public InstanceOverlay(OverlayWindowExample win) => m_Window = win;
        public override VisualElement CreatePanelContent() => new Label() { text = $"Hello from {m_Window.name}!" };
    }

    // Persistent overlays are always available in the Overlay Menu. An Overlay is made persistent by assigning the
    // `editorWindowType` property in `OverlayAttribute`.
    [Overlay(typeof(OverlayWindowExample), "Persistent Overlay", defaultDisplay = true)]
    class PersistentOverlay : Overlay
    {
        public override VisualElement CreatePanelContent() => new Label() { text = "Hello, I'm always available!" };
    }

    [MenuItem("Window/Overlay Window")]
    static void Init() => GetWindow<OverlayWindowExample>();

    void OnEnable() => m_Overlay = new InstanceOverlay(this);

    void OnGUI()
    {
        EditorGUI.BeginChangeCheck();
        m_ShowOverlay = EditorGUILayout.Toggle("Show Overlay", m_ShowOverlay);
        if (EditorGUI.EndChangeCheck())
        {
            if (m_ShowOverlay)
                overlayCanvas.Add(m_Overlay);
            else
                overlayCanvas.Remove(m_Overlay);
        }
    }
}
```

Overlays can be shown in the active [SceneView](SceneView.md) through [SceneView.AddOverlayToActiveView](SceneView.AddOverlayToActiveView.md) and [SceneView.RemoveOverlayFromActiveView](SceneView.RemoveOverlayFromActiveView.md). This is useful for [EditorTool](EditorTools.EditorTool.md)s that need to show UI.

```csharp
using System.Linq;
using UnityEngine;
using UnityEditor;
using UnityEditor.EditorTools;
using UnityEditor.Overlays;
using UnityEngine.UIElements;

// A simple tool that moves the selected transforms using an Overlay interface.
[EditorTool("Offset", typeof(Transform))]
public class OffsetTool : EditorTool
{
    // By default, overlays added to the canvas are not displayed. Setting the `defaultDisplay` property ensures that the
    // first time this Overlay is added to a canvas it will be visible.
    [Overlay(defaultDisplay = true)]
    class OffsetToolOverlay : Overlay
    {
        Transform[] selection;

        public OffsetToolOverlay(Transform[] targets) => selection = targets;

        public override VisualElement CreatePanelContent()
        {
            var root = new VisualElement();
            root.Add(new Button(() => Move(Vector3.right)) { text = "Move Right" });
            root.Add(new Button(() => Move(Vector3.up)) { text = "Move Up" });
            root.Add(new Button(() => Move(Vector3.forward)) { text = "Move Forward" });
            return root;
        }

        void Move(Vector3 direction)
        {
            Undo.RecordObjects(selection, "Move Selection");
            foreach (var transform in selection)
                transform.position += direction;
        }
    }

    OffsetToolOverlay m_Overlay;

    public override void OnActivated()
    {
        SceneView.AddOverlayToActiveView(m_Overlay = new OffsetToolOverlay(targets.Select(x => x as Transform).ToArray()));
    }

    public override void OnWillBeDeactivated()
    {
        SceneView.RemoveOverlayFromActiveView(m_Overlay);
    }
}
```

To create an Overlay that is dockable in a toolbar, see [ToolbarOverlay](Overlays.ToolbarOverlay.md).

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
| [CreatePanelContent](Overlays.Overlay.CreatePanelContent.md) | Implement this method to return your visual element content. |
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
