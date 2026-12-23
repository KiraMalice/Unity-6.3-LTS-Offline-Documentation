---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication.html"
source_sha256: a9139edca9746bfdb2d149753ae4356da9e1c3a55169a3a65b15971e0d18c87d
---

# EditorApplication

class in
UnityEditor

## Declaration

```csharp

```

### Description

Provides a collection of static utilities, properties, and events to interact with the Unity Editor application itself.

Use `EditorApplication` to check various properties in the current Editor session or as a building block to create custom tools and workflows. For more information on extending the Editor, refer to [Support for Editor UI](../Manual/UIE-support-for-editor-ui.md).  
  
Note that this class is only available in the Editor. For similar functionalities that relate to the project you are building, refer to [Application](Application.md).  
  
In the following example, we are using the `EditorApplication` class to create a custom workflow allowing you to start your game from the main scene, as defined in the build profile, without requiring you to navigate to it manually. We then restore your authoring state when you return to edit mode.

```csharp
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine.SceneManagement;

[InitializeOnLoad]
public static class PlayFromFirstScene
{
    static SceneSetup[] s_PreviousAuthoringSceneSetup;

    [MenuItem("Examples/Play From First Scene", isValidateFunction: true)]
    static bool CanExecute()
    {
        return SceneManager.sceneCountInBuildSettings > 0 && !EditorApplication.isPlayingOrWillChangePlaymode;
    }

    [MenuItem("Examples/Play From First Scene")]
    static void Execute()
    {
        if (!EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo())
            return;

        s_PreviousAuthoringSceneSetup = EditorSceneManager.GetSceneManagerSetup();
        EditorSceneManager.OpenScene(SceneUtility.GetScenePathByBuildIndex(0), OpenSceneMode.Single);
        EditorApplication.EnterPlaymode();
    }

    static PlayFromFirstScene()
    {
        EditorApplication.playModeStateChanged += OnPlaymodeStateChanged;
    }

    static void OnPlaymodeStateChanged(PlayModeStateChange state)
    {
        if (state == PlayModeStateChange.EnteredEditMode && s_PreviousAuthoringSceneSetup != null)
        {
            EditorSceneManager.RestoreSceneManagerSetup(s_PreviousAuthoringSceneSetup);
            s_PreviousAuthoringSceneSetup = null;
        }
    }
}
```

Additional resources: [Application](Application.md), [EditorWindow](EditorWindow.md), [Editor](Editor.md).

### Static Properties

| Property | Description |
| --- | --- |
| [applicationContentsPath](EditorApplication-applicationContentsPath.md) | Path to the Unity editor contents folder. (Read Only) |
| [applicationPath](EditorApplication-applicationPath.md) | Gets the path to the Unity Editor application. (Read Only) |
| [applicationToolsPath](EditorApplication-applicationToolsPath.md) | Path to the Unity Editor Tools folder. (Read Only) |
| [contextualPropertyMenu](EditorApplication-contextualPropertyMenu.md) | Callback raised whenever the user context-clicks on a property in an Inspector. |
| [delayCall](EditorApplication-delayCall.md) | Delegate which is called once after all inspectors update. |
| [hierarchyWindowItemOnGUI](EditorApplication-hierarchyWindowItemOnGUI.md) | Delegate for OnGUI events for every visible list item in the HierarchyWindow. |
| [isCompiling](EditorApplication-isCompiling.md) | Is editor currently compiling scripts? (Read Only) |
| [isCreateFromTemplate](EditorApplication-isCreateFromTemplate.md) | Returns true if the current project was created from a template project. |
| [isFocused](EditorApplication-isFocused.md) | Whether the Editor is the focused window of the operating system. (Read Only) |
| [isPaused](EditorApplication-isPaused.md) | Whether the Editor is paused. |
| [isPlaying](EditorApplication-isPlaying.md) | Whether the Editor is in Play mode. |
| [isPlayingOrWillChangePlaymode](EditorApplication-isPlayingOrWillChangePlaymode.md) | Editor application state which is true only when the Editor is currently in or about to enter Play mode. (Read Only) |
| [isRemoteConnected](EditorApplication-isRemoteConnected.md) | Is editor currently connected to Unity Remote 4 client app. |
| [isTemporaryProject](EditorApplication-isTemporaryProject.md) | Returns true if the current project was created as a temporary project. |
| [isUpdating](EditorApplication-isUpdating.md) | True if the Editor is currently refreshing the AssetDatabase. |
| [modifierKeysChanged](EditorApplication-modifierKeysChanged.md) | Delegate for changed keyboard modifier keys. |
| [projectWindowItemInstanceOnGUI](EditorApplication-projectWindowItemInstanceOnGUI.md) | Delegate for OnGUI events for every visible list item in the ProjectWindow. |
| [projectWindowItemOnGUI](EditorApplication-projectWindowItemOnGUI.md) | Delegate for OnGUI events for every visible list item in the ProjectWindow. |
| [searchChanged](EditorApplication-searchChanged.md) | Callback raised whenever the contents of a window's search box are changed. |
| [timeSinceStartup](EditorApplication-timeSinceStartup.md) | The time since the editor was started. (Read Only) |
| [update](EditorApplication-update.md) | Delegate called periodically at the editor's tick rate for performing checks or updates. |

### Static Methods

| Method | Description |
| --- | --- |
| [Beep](EditorApplication.Beep.md) | Plays system beep sound. |
| [DirtyHierarchyWindowSorting](EditorApplication.DirtyHierarchyWindowSorting.md) | Set the hierarchy sorting method as dirty. |
| [EnterPlaymode](EditorApplication.EnterPlaymode.md) | Switches the editor to Play mode. |
| [ExecuteMenuItem](EditorApplication.ExecuteMenuItem.md) | Invokes the menu item in the specified path. |
| [Exit](EditorApplication.Exit.md) | Exit the Unity editor application. |
| [ExitPlaymode](EditorApplication.ExitPlaymode.md) | Switches the editor to Edit mode. |
| [LockReloadAssemblies](EditorApplication.LockReloadAssemblies.md) | Prevents loading of assemblies when it is inconvenient. |
| [OpenProject](EditorApplication.OpenProject.md) | Open another project. |
| [QueuePlayerLoopUpdate](EditorApplication.QueuePlayerLoopUpdate.md) | Normally, a player loop update will occur in the editor when the Scene has been modified. This method allows you to queue a player loop update regardless of whether the Scene has been modified. |
| [RepaintHierarchyWindow](EditorApplication.RepaintHierarchyWindow.md) | Can be used to ensure repaint of the HierarchyWindow. |
| [RepaintProjectWindow](EditorApplication.RepaintProjectWindow.md) | Can be used to ensure repaint of the ProjectWindow. |
| [SetTemporaryProjectKeepPath](EditorApplication.SetTemporaryProjectKeepPath.md) | Sets the path that Unity should store the current temporary project at, when the project is closed. |
| [Step](EditorApplication.Step.md) | Perform a single frame step. |
| [UnlockReloadAssemblies](EditorApplication.UnlockReloadAssemblies.md) | Must be called after LockReloadAssemblies, to reenable loading of assemblies. |
| [UpdateMainWindowTitle](EditorApplication.UpdateMainWindowTitle.md) | Force Unity Editor to update its window title. This function is automatically called when a new scene is loaded or when the editor starts. A user having register a callback on EditorApplication.updateMainWindowTitle can call this function to force an update of the title. |

### Events

| Event | Description |
| --- | --- |
| [focusChanged](EditorApplication-focusChanged.md) | Raises when the Editor gets or loses focus in the operating system. |
| [hierarchyChanged](EditorApplication-hierarchyChanged.md) | Event that is raised when an object or group of objects in the hierarchy changes. |
| [pauseStateChanged](EditorApplication-pauseStateChanged.md) | Event that is raised whenever the Editor's pause state changes. |
| [playModeStateChanged](EditorApplication-playModeStateChanged.md) | Event that is raised whenever the Editor's play mode state changes. |
| [projectChanged](EditorApplication-projectChanged.md) | Event that is raised whenever the state of the project changes. |
| [quitting](EditorApplication-quitting.md) | Unity raises this event when the editor application is quitting. |
| [updateMainWindowTitle](EditorApplication-updateMainWindowTitle.md) | Register a custom callback to specify how the Unity Editor title can be generated. Unity will trigger this callback when a new scene is loaded , when Unity starts or when EditorApplication.UpdateMainWindowTitle is called. |
| [wantsToQuit](EditorApplication-wantsToQuit.md) | Unity raises this event when the editor application wants to quit. |

### Delegates

| Delegate | Description |
| --- | --- |
| [CallbackFunction](EditorApplication.CallbackFunction.md) | Delegate to be called from EditorApplication callbacks. |
| [HierarchyWindowItemCallback](EditorApplication.HierarchyWindowItemCallback.md) | Delegate to be called for every visible list item in the HierarchyWindow on every OnGUI event. |
| [ProjectWindowItemCallback](EditorApplication.ProjectWindowItemCallback.md) | Delegate to be called for every visible list item in the ProjectWindow on every OnGUI event. Use this if you if you want to extend the functionality of the Project window. For example, to display information or tools relating to the assets that are visible. |
| [ProjectWindowItemInstanceCallback](EditorApplication.ProjectWindowItemInstanceCallback.md) | Delegate to be called for every visible list item in the ProjectWindow on every OnGUI event. Use this if you if you want to extend the functionality of the Project window. For example, to display information or tools relating to the assets or sub-assets that are visible. |
| [SerializedPropertyCallbackFunction](EditorApplication.SerializedPropertyCallbackFunction.md) | Delegate to be called from EditorApplication contextual inspector callbacks. |
