---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneViewCameraWindow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneViewCameraWindow.html"
source_sha256: 98040659432be3868c8e5e033327b25eac84f85691981032c97cd29d0ef2ff36
---

# SceneViewCameraWindow

class in
UnityEditor

/

Inherits from:[PopupWindowContent](PopupWindowContent.md)

## Declaration

```csharp

```

### Description

Use this class to instantiate a [SceneViewCameraWindow](SceneViewCameraWindow.md) window.

The [SceneViewCameraWindow](SceneViewCameraWindow.md) window displays settings for the [SceneView](SceneView.md) camera.

### Constructors

| Constructor | Description |
| --- | --- |
| [SceneViewCameraWindow](SceneViewCameraWindow-ctor.md) | Creates an instance of the SceneViewCameraWindow window. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetWindowSize](SceneViewCameraWindow.GetWindowSize.md) | Retrieves the dimensions of the SceneViewCameraWindow window. |
| [OnGUI](SceneViewCameraWindow.OnGUI.md) | A callback used for drawing the GUI controls of the SceneViewCameraWindow window. |

### Events

| Event | Description |
| --- | --- |
| [additionalSettingsGui](SceneViewCameraWindow-additionalSettingsGui.md) | Subscribe to this event to receive a callback when the SceneViewCameraWindow.OnGUI function is called. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [editorWindow](PopupWindowContent-editorWindow.md) | The EditorWindow that contains the popup content. |

### Public Methods

| Method | Description |
| --- | --- |
| [CreateGUI](PopupWindowContent.CreateGUI.md) | Creates custom GUI with UI Toolkit for the popup. |
| [OnClose](PopupWindowContent.OnClose.md) | Callback when the popup window is closed. |
| [OnOpen](PopupWindowContent.OnOpen.md) | Callback when the popup window is opened. |
