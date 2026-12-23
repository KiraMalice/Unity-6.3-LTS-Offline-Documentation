---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PopupWindow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PopupWindow.html"
source_sha256: 9148d13925e5316b870d17ca055dfd7aad42da7510368eacbdf49d363a5a0de8
---

# PopupWindow

class in
UnityEditor

/

Inherits from:[EditorWindow](EditorWindow.md)

## Declaration

```csharp

```

### Description

Class used to display popup windows that inherit from [PopupWindowContent](PopupWindowContent.md).

Popup Windows are borderless, and not draggable or resizable. They also will automatically close when they lose focus. They are intended to show short-lived information or options.  
  
An example of a Popup window in the editor is the "Scene View Effects" options, in the Editor's Scene View toolbar:  
  
![](../../StaticFiles/ScriptRefImages/PopupExampleSceneViewFX.png)  
  
Below is an example of a custom popup window which is displayed via a button in an editor window. The Popup has three toggle values, and will automatically close when it loses focus. The example is given as two scripts. The first defines an editor window that can be opened via a menu item. That editor window has a button which shows the popup. The second script defines the contents of the popup itself as a separate class.  
  
First, this is the code for the simple editor window which launches the popup:

```csharp
using UnityEngine;
using UnityEditor;

public class EditorWindowWithPopup : EditorWindow
{
    // Add menu item
    [MenuItem("Examples/Popup Example")]
    static void Init()
    {
        EditorWindow window = EditorWindow.CreateInstance<EditorWindowWithPopup>();
        window.Show();
    }

    Rect buttonRect;
    void OnGUI()
    {
        {
            GUILayout.Label("Editor window with Popup example", EditorStyles.boldLabel);
            if (GUILayout.Button("Popup Options", GUILayout.Width(200)))
            {
                PopupWindow.Show(buttonRect, new PopupExample());
            }
            if (Event.current.type == EventType.Repaint) buttonRect = GUILayoutUtility.GetLastRect();
        }
    }
}
```

Next, this is the code for the popup itself:

```csharp
using UnityEngine;
using UnityEditor;

public class PopupExample : PopupWindowContent
{
    bool toggle1 = true;
    bool toggle2 = true;
    bool toggle3 = true;

    public override Vector2 GetWindowSize()
    {
        return new Vector2(200, 150);
    }

    public override void OnGUI(Rect rect)
    {
        GUILayout.Label("Popup Options Example", EditorStyles.boldLabel);
        toggle1 = EditorGUILayout.Toggle("Toggle 1", toggle1);
        toggle2 = EditorGUILayout.Toggle("Toggle 2", toggle2);
        toggle3 = EditorGUILayout.Toggle("Toggle 3", toggle3);
    }

    public override void OnOpen()
    {
        Debug.Log("Popup opened: " + this);
    }

    public override void OnClose()
    {
        Debug.Log("Popup closed: " + this);
    }
}
```

Each of these should be saved as separate files named after their class name. Neither are behaviours, so you do not need to place them on a gameobject. Once they are in your project, try it by going to the new "Example" menu and selecting Popup Example. Then click the button in the new editor window to reveal the popup options window.  
  
![](../../StaticFiles/ScriptRefImages/PopupExampleCustom.png).

### Static Properties

| Property | Description |
| --- | --- |
| [invalidSizeLabelUssClassName](PopupWindow-invalidSizeLabelUssClassName.md) | USS class name for the label displayed when the content has an invalid size. |

### Protected Methods

| Method | Description |
| --- | --- |
| [OnDisable](PopupWindow.OnDisable.md) | See ScriptableObject.OnEnable. |
| [OnEnable](PopupWindow.OnEnable.md) | See ScriptableObject.OnDisable. |

### Static Methods

| Method | Description |
| --- | --- |
| [Show](PopupWindow.Show.md) | Show a popup with the given PopupWindowContent. |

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
| [OnValidate](ScriptableObject.OnValidate.md) | Editor-only function that Unity calls when the script is loaded or a value changes in the Inspector. |
| [Reset](ScriptableObject.Reset.md) | Reset to default values. |

### Events

| Event | Description |
| --- | --- |
| [windowFocusChanged](EditorWindow-windowFocusChanged.md) | Called whenever the focused editor window is changed. |
