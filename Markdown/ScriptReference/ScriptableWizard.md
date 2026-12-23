---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ScriptableWizard.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ScriptableWizard.html"
source_sha256: fa22292c0d9b702a6a28090415487ebbe94ba25667274504d7baffed4c74c92e
---

# ScriptableWizard

class in
UnityEditor

/

Inherits from:[EditorWindow](EditorWindow.md)

## Declaration

```csharp

```

### Description

Derive from this class to create an editor wizard.

Editor wizards are typically opened using a menu item.

```csharp
// Creates a simple wizard that lets you create a Light GameObject
// or if the user clicks in "Apply", it will set the color of the currently
// object selected to red

using UnityEditor;
using UnityEngine;

public class WizardCreateLight : ScriptableWizard
{
    public float range = 500;
    public Color color = Color.red;

    [MenuItem("GameObject/Create Light Wizard")]
    static void CreateWizard()
    {
        ScriptableWizard.DisplayWizard<WizardCreateLight>("Create Light", "Create", "Apply");
        //If you don't want to use the secondary button simply leave it out:
        //ScriptableWizard.DisplayWizard<WizardCreateLight>("Create Light", "Create");
    }

    void OnWizardCreate()
    {
        GameObject go = new GameObject("New Light");
        Light lt = go.AddComponent<Light>();
        lt.range = range;
        lt.color = color;
    }

    void OnWizardUpdate()
    {
        helpString = "Please set the color of the light!";
    }

    // When the user presses the "Apply" button OnWizardOtherButton is called.
    void OnWizardOtherButton()
    {
        if (Selection.activeTransform != null)
        {
            Light lt = Selection.activeTransform.GetComponent<Light>();

            if (lt != null)
            {
                lt.color = Color.red;
            }
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [createButtonName](ScriptableWizard-createButtonName.md) | Allows you to set the text shown on the create button of the wizard. |
| [errorString](ScriptableWizard-errorString.md) | Allows you to set the error text of the wizard. |
| [helpString](ScriptableWizard-helpString.md) | Allows you to set the help text of the wizard. |
| [isValid](ScriptableWizard-isValid.md) | Allows you to enable and disable the wizard create button, so that the user can not click it. |
| [otherButtonName](ScriptableWizard-otherButtonName.md) | Allows you to set the text shown on the optional other button of the wizard. Leave this parameter out to leave the button out. |

### Protected Methods

| Method | Description |
| --- | --- |
| [DrawWizardGUI](ScriptableWizard.DrawWizardGUI.md) | Will be called for drawing contents when the ScriptableWizard needs to update its GUI. |

### Static Methods

| Method | Description |
| --- | --- |
| [DisplayWizard](ScriptableWizard.DisplayWizard.md) | Creates a wizard. |

### Messages

| Message | Description |
| --- | --- |
| [OnWizardCreate](ScriptableWizard.OnWizardCreate.md) | This is called when the user clicks on the Create button. |
| [OnWizardOtherButton](ScriptableWizard.OnWizardOtherButton.md) | Allows you to provide an action when the user clicks on the other button. |
| [OnWizardUpdate](ScriptableWizard.OnWizardUpdate.md) | This is called when the wizard is opened or whenever the user changes something in the wizard. |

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
