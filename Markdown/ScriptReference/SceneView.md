---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneView.html"
source_sha256: 5914b306673c304577e2e4f259ddb52f36cce60af75698e71cafc6d267d5236e
---

# SceneView

class in
UnityEditor

/

Inherits from:[EditorWindow](EditorWindow.md)

  

Implements interfaces:[IHasCustomMenu](IHasCustomMenu.md), [ISupportsOverlays](Overlays.ISupportsOverlays.md)

## Declaration

```csharp

```

### Description

Use this class to manage [SceneView](SceneView.md) settings, change the [SceneView](SceneView.md) camera properties, subscribe to events, call [SceneView](SceneView.md) methods, and render open scenes.

### Static Properties

| Property | Description |
| --- | --- |
| [currentDrawingSceneView](SceneView-currentDrawingSceneView.md) | The SceneView that is being drawn. |
| [lastActiveSceneView](SceneView-lastActiveSceneView.md) | The SceneView that was most recently in focus. |
| [lastActiveSceneViewChanged](SceneView-lastActiveSceneViewChanged.md) | Register to this callback to get notified when the active Scene View changes. |
| [sceneViews](SceneView-sceneViews.md) | The list of all open Scene view windows. |
| [selectedOutlineColor](SceneView-selectedOutlineColor.md) | Gets the Color of selected outline. |

### Properties

| Property | Description |
| --- | --- |
| [audioPlay](SceneView-audioPlay.md) | Enables or disables Scene view audio effects. |
| [camera](SceneView-camera.md) | The Camera that is rendering this SceneView. |
| [cameraDistance](SceneView-cameraDistance.md) | The distance from camera to pivot. |
| [cameraMode](SceneView-cameraMode.md) | The current DrawCameraMode for the Scene view camera. |
| [cameraSettings](SceneView-cameraSettings.md) | Use CameraSettings to set the properties for the SceneView Camera. |
| [cameraViewport](SceneView-cameraViewport.md) | The position and size of the area that the camera renders. |
| [drawGizmos](SceneView-drawGizmos.md) | Sets the visibility of all Gizmos in the Scene view. |
| [in2DMode](SceneView-in2DMode.md) | Whether the SceneView is in 2D mode. |
| [isRotationLocked](SceneView-isRotationLocked.md) | Whether the Scene view camera can be rotated. |
| [isUsingSceneFiltering](SceneView-isUsingSceneFiltering.md) | Whether this SceneView is using scene filtering. |
| [lastSceneViewRotation](SceneView-lastSceneViewRotation.md) | When the Scene view is in 2D mode, this property contains the last camera rotation. |
| [orthographic](SceneView-orthographic.md) | Whether the Scene view camera is set to orthographic mode. |
| [pivot](SceneView-pivot.md) | The central point that the camera orbits within the Scene view. |
| [rotation](SceneView-rotation.md) | The direction of the camera to the pivot of the SceneView. |
| [sceneLighting](SceneView-sceneLighting.md) | Whether lighting is enabled or disabled in the Scene view. |
| [sceneViewState](SceneView-sceneViewState.md) | Use SceneViewState to set the debug options for the Scene view. |
| [showGrid](SceneView-showGrid.md) | Gets or sets whether to enable the grid for an instance of the SceneView. |
| [size](SceneView-size.md) | The size of the Scene view measured diagonally. |
| [validateTrueMetals](SceneView-validateTrueMetals.md) | Whether the albedo is black for materials with an average specular color above 0.45. |

### Public Methods

| Method | Description |
| --- | --- |
| [AlignViewToObject](SceneView.AlignViewToObject.md) | Moves the Scene view to frame a transform. |
| [AlignWithView](SceneView.AlignWithView.md) | Aligns the current selection with the position and rotation of the Scene view camera. |
| [Frame](SceneView.Frame.md) | Frames the given bounds in the Scene view. |
| [FrameSelected](SceneView.FrameSelected.md) | Frame the object selection in the Scene view. |
| [IsCameraDrawModeEnabled](SceneView.IsCameraDrawModeEnabled.md) | Returns true if mode is enabled in the current rendering setup, including custom validators. |
| [IsCameraDrawModeSupported](SceneView.IsCameraDrawModeSupported.md) | Checks if the current rendering configuration supports the CameraMode. The check includes custom validators. |
| [LookAt](SceneView.LookAt.md) | Moves the Scene view to focus on a target. |
| [LookAtDirect](SceneView.LookAtDirect.md) | LookAt without animating the scene movement. |
| [MoveToView](SceneView.MoveToView.md) | Transforms all selected object to the scene pivot. |
| [ResetCameraSettings](SceneView.ResetCameraSettings.md) | Resets the CameraSettings for the SceneView Camera to default. |
| [SetSceneViewShaderReplace](SceneView.SetSceneViewShaderReplace.md) | Sets a replacement shader for rendering this Scene view. |

### Protected Methods

| Method | Description |
| --- | --- |
| [SupportsStageHandling](SceneView.SupportsStageHandling.md) | Override this method to control whether the Scene view should change when you switch from one stage to another stage. |

### Static Methods

| Method | Description |
| --- | --- |
| [AddCameraMode](SceneView.AddCameraMode.md) | Add a custom camera mode to the Scene view camera mode list. |
| [AddOverlayToActiveView](SceneView.AddOverlayToActiveView.md) | Add an Overlay to be displayed in the last focused Scene View. Overlays added to this static list will be automatically moved to the last active Scene View, and are displayed until removed. |
| [ClearUserDefinedCameraModes](SceneView.ClearUserDefinedCameraModes.md) | Remove all user-defined camera modes. |
| [FrameLastActiveSceneView](SceneView.FrameLastActiveSceneView.md) | Frames the currently selected object(s) in the last active Scene view. |
| [GetAllSceneCameras](SceneView.GetAllSceneCameras.md) | Retrieves an array of all camera components from all open Scene views. |
| [GetBuiltinCameraMode](SceneView.GetBuiltinCameraMode.md) | Gets the built-in CameraMode that matches the specified DrawCameraMode. |
| [RemoveOverlayFromActiveView](SceneView.RemoveOverlayFromActiveView.md) | Remove an Overlay from displaying in the last focused Scene View. |
| [RepaintAll](SceneView.RepaintAll.md) | Repaints every open SceneView. |

### Events

| Event | Description |
| --- | --- |
| [beforeSceneGui](SceneView-beforeSceneGui.md) | The event issued when the OnGUI method is called. |
| [duringSceneGui](SceneView-duringSceneGui.md) | Subscribe to this event to receive a callback whenever the Scene view calls the OnGUI method. |
| [gridVisibilityChanged](SceneView-gridVisibilityChanged.md) | Invoked when grid visibility changes. |
| [onCameraModeChanged](SceneView-onCameraModeChanged.md) | An event that is invoked when the selected cameraMode changes. |
| [onValidateCameraMode](SceneView-onValidateCameraMode.md) | A multicast delegate for custom render pipelines to specify support for a requested CameraMode. |

### Inherited Members

### Static Properties

| Property | Description |
| --- | --- |
| [focusedWindow](EditorWindow-focusedWindow.md) | The EditorWindow which currently has keyboard focus. (Read Only) |
| [mouseOverWindow](EditorWindow-mouseOverWindow.md) | The EditorWindow currently under the mouse cursor. (Read Only) |

### Properties

| Property | Description |
| --- | --- |
| [autoRepaintOnSceneChange](EditorWindow-autoRepaintOnSceneChange.md) | Enable this property to automatically repaint the window when the SceneView is modified. |
| [dataModeController](EditorWindow-dataModeController.md) | An instance of IDataModeController to handle DataMode functionalities for the current window. |
| [docked](EditorWindow-docked.md) | Returns true if EditorWindow is docked. |
| [EditorWindow](EditorWindow-m_Parent.md) | Dockarea we're inside. |
| [hasFocus](EditorWindow-hasFocus.md) | Returns true if EditorWindow is focused. |
| [hasUnsavedChanges](EditorWindow-hasUnsavedChanges.md) | This property specifies whether the Editor prompts the user to save or discard unsaved changes before the window closes. |
| [maximized](EditorWindow-maximized.md) | Whether or not this window is maximized? |
| [maxSize](EditorWindow-maxSize.md) | The maximum size of this window when it is floating or modal. The maximum size is not used when the window is docked. |
| [minSize](EditorWindow-minSize.md) | The minimum size of this window when it is floating or modal. The minimum size is not used when the window is docked. |
| [overlayCanvas](EditorWindow-overlayCanvas.md) | The OverlayCanvas for this window. |
| [position](EditorWindow-position.md) | The desired position of the window in screen space. |
| [rootVisualElement](EditorWindow-rootVisualElement.md) | Retrieves the root visual element of this window hierarchy. |
| [saveChangesMessage](EditorWindow-saveChangesMessage.md) | The message that displays to the user if they are prompted to save |
| [titleContent](EditorWindow-titleContent.md) | The GUIContent used for drawing the title of EditorWindows. |
| [wantsLessLayoutEvents](EditorWindow-wantsLessLayoutEvents.md) | Specifies whether a layout pass is performed before all user events (for example, EventType.MouseDown or EventType.KeyDown), or is only performed before repaint events. |
| [wantsMouseEnterLeaveWindow](EditorWindow-wantsMouseEnterLeaveWindow.md) | Checks whether MouseEnterWindow and MouseLeaveWindow events are received in the GUI in this Editor window. |
| [wantsMouseMove](EditorWindow-wantsMouseMove.md) | Checks whether MouseMove events are received in the GUI in this Editor window. |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [BeginWindows](EditorWindow.BeginWindows.md) | Mark the beginning area of all popup windows. |
| [Close](EditorWindow.Close.md) | Close the editor window. |
| [DiscardChanges](EditorWindow.DiscardChanges.md) | Discards unsaved changes to the contents of the window. |
| [EndWindows](EditorWindow.EndWindows.md) | Close a window group started with EditorWindow.BeginWindows. |
| [Focus](EditorWindow.Focus.md) | Moves keyboard focus to another EditorWindow. |
| [GetExtraPaneTypes](EditorWindow.GetExtraPaneTypes.md) | Gets the extra types of EditorWindow associated with the current window. |
| [RemoveNotification](EditorWindow.RemoveNotification.md) | Stop showing notification message. |
| [Repaint](EditorWindow.Repaint.md) | Make the window repaint. This queues a command to render the window on the next frame. |
| [SaveChanges](EditorWindow.SaveChanges.md) | Performs a save action on the contents of the window. |
| [SendEvent](EditorWindow.SendEvent.md) | Sends an Event to a window. |
| [Show](EditorWindow.Show.md) | Show the EditorWindow window. |
| [ShowAsDropDown](EditorWindow.ShowAsDropDown.md) | Shows a window with dropdown behaviour and styling. |
| [ShowAuxWindow](EditorWindow.ShowAuxWindow.md) | Show the editor window in the auxiliary window. |
| [ShowModal](EditorWindow.ShowModal.md) | Show modal editor window. |
| [ShowModalUtility](EditorWindow.ShowModalUtility.md) | Shows the EditorWindow as a floating modal window. |
| [ShowNotification](EditorWindow.ShowNotification.md) | Show a notification message. |
| [ShowPopup](EditorWindow.ShowPopup.md) | Shows an Editor window using popup-style framing. |
| [ShowTab](EditorWindow.ShowTab.md) | Shows a docked Editor window. |
| [ShowUtility](EditorWindow.ShowUtility.md) | Show the EditorWindow as a floating utility window. |
| [TryGetOverlay](EditorWindow.TryGetOverlay.md) | Get an Overlay with matching ID from an EditorWindow canvas. |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Protected Methods

| Method | Description |
| --- | --- |
| [OnBackingScaleFactorChanged](EditorWindow.OnBackingScaleFactorChanged.md) | Called when the UI scaling for this EditorWindow is changed. |

### Static Methods

| Method | Description |
| --- | --- |
| [CreateWindow](EditorWindow.CreateWindow.md) | Creates an EditorWindow of type T. |
| [FocusWindowIfItsOpen](EditorWindow.FocusWindowIfItsOpen.md) | Focuses the first found EditorWindow of specified type if it is open. |
| [GetWindow](EditorWindow.GetWindow.md) | Returns the first EditorWindow of type windowType which is currently on the screen. |
| [GetWindowWithRect](EditorWindow.GetWindowWithRect.md) | Returns the first EditorWindow of type t which is currently on the screen. |
| [HasOpenInstances](EditorWindow.HasOpenInstances.md) | Checks if an editor window is open. |
| [Destroy](Object.Destroy.md) | Removes a GameObject, component, or asset. |
| [DestroyImmediate](Object.DestroyImmediate.md) | Destroys the specified object immediately. Use with caution and in Edit mode only. |
| [DontDestroyOnLoad](Object.DontDestroyOnLoad.md) | Do not destroy the target Object when loading a new Scene. |
| [FindAnyObjectByType](Object.FindAnyObjectByType.md) | Retrieves any active loaded object of Type T. |
| [FindFirstObjectByType](Object.FindFirstObjectByType.md) | Retrieves the first active loaded object of Type type. |
| [FindObjectsByType](Object.FindObjectsByType.md) | Retrieves a list of all loaded objects of Type type and sorts the results according to sortMode. |
| [Instantiate](Object.Instantiate.md) | Clones the object original and returns the clone. |
| [InstantiateAsync](Object.InstantiateAsync.md) | Captures a snapshot of the original object that's related to another GameObject and obtains an AsyncInstantiateOperation instance of the resulting objects. |
| [CreateInstance](ScriptableObject.CreateInstance.md) | Creates an instance of a scriptable object. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |

### Messages

| Message | Description |
| --- | --- |
| [Awake](EditorWindow.Awake.md) | Called as the new window is opened. |
| [CreateGUI](EditorWindow.CreateGUI.md) | CreateGUI is called when the EditorWindow's rootVisualElement is ready to be populated. |
| [hasUnsavedChanges](EditorWindow-hasUnsavedChanges.md) | This property specifies whether the Editor prompts the user to save or discard unsaved changes before the window closes. |
| [OnBecameInvisible](EditorWindow.OnBecameInvisible.md) | Called after the window is removed from a container view, or is no longer visible within a tabbed collection of EditorWindow. |
| [OnBecameVisible](EditorWindow.OnBecameVisible.md) | Called after the window is added to a container view. |
| [OnDestroy](EditorWindow.OnDestroy.md) | OnDestroy is called to close the EditorWindow window. |
| [OnFocus](EditorWindow.OnFocus.md) | Called when the window gets keyboard focus. |
| [OnGUI](EditorWindow.OnGUI.md) | Implement your own editor GUI here. |
| [OnHierarchyChange](EditorWindow.OnHierarchyChange.md) | Handler for message that is sent when an object or group of objects in the hierarchy changes. |
| [OnInspectorUpdate](EditorWindow.OnInspectorUpdate.md) | OnInspectorUpdate is called at 10 frames per second to give the inspector a chance to update. |
| [OnLostFocus](EditorWindow.OnLostFocus.md) | Called when the window loses keyboard focus. |
| [OnProjectChange](EditorWindow.OnProjectChange.md) | Handler for message that is sent whenever the state of the project changes. |
| [OnSelectionChange](EditorWindow.OnSelectionChange.md) | Called whenever the selection has changed. |
| [saveChangesMessage](EditorWindow-saveChangesMessage.md) | The message that displays to the user if they are prompted to save |
| [Update](EditorWindow.Update.md) | Called multiple times per second on all visible windows. |
| [Awake](ScriptableObject.Awake.md) | Called when an instance of ScriptableObject is created. |
| [OnDestroy](ScriptableObject.OnDestroy.md) | This function is called when the scriptable object will be destroyed. |
| [OnDisable](ScriptableObject.OnDisable.md) | This function is called when the scriptable object goes out of scope. |
| [OnEnable](ScriptableObject.OnEnable.md) | This function is called when the object is loaded. |
| [OnValidate](ScriptableObject.OnValidate.md) | Editor-only function that Unity calls when the script is loaded or a value changes in the Inspector. |
| [Reset](ScriptableObject.Reset.md) | Reset to default values. |

### Events

| Event | Description |
| --- | --- |
| [windowFocusChanged](EditorWindow-windowFocusChanged.md) | Called whenever the focused editor window is changed. |
