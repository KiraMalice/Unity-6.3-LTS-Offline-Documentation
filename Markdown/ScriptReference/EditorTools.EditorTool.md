---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorTools.EditorTool.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorTools.EditorTool.html"
source_sha256: 43de75eb691ac3a3c69860209a546225af53012ae2ceddf1fd1c4026b202e508
---

# EditorTool

class in
UnityEditor.EditorTools

/

Inherits from:[ScriptableObject](ScriptableObject.md)

## Declaration

```csharp

```

### Description

Use this class to implement editor tools. This is the base class from which all editor tools are inherited.

Use this class with [EditorToolAttribute](EditorTools.EditorToolAttribute.md) to register custom editor tools with the Editor.  
  
There are two basic types of tools, Global and Component. See [EditorToolAttribute](EditorTools.EditorToolAttribute.md) for information on how to designate a tool as Global or Component.  
  
Global tools are like the built-in Move, Rotate, Scale tools. They are always available, and work with whatever is in the current [Selection](Selection.md).  
  
Component tools, similar to [CustomEditor](CustomEditor.md), are specific to a [Component](Component.md). These tools are made available when the active selection contains an editable type.

```csharp
using UnityEditor;
using UnityEditor.EditorTools;
using UnityEditor.ShortcutManagement;
using UnityEngine;

// Example MonoBehaviour that oscillates a transform position between two points.
public class Platform : MonoBehaviour
{
    [SerializeField]
    Vector3 m_Start = new Vector3(-10, 0f, 0f);

    [SerializeField]
    Vector3 m_End = new Vector3(10f, 0f, 0f);

    [SerializeField]
    float m_Speed = .2f;

    public Vector3 start
    {
        get => m_Start;
        set => m_Start = value;
    }

    public Vector3 end
    {
        get => m_End;
        set => m_End = value;
    }

    public float speed
    {
        get => m_Speed;
        set => m_Speed = value;
    }

    void Update()
    {
        SnapToPath(Time.time);
    }

    public void SnapToPath(float time)
    {
        transform.position = Vector3.Lerp(m_Start, m_End, (Mathf.Sin(time * m_Speed) + 1) * .5f);
    }
}

// The second argument in the EditorToolAttribute flags this as a Component tool. That means that it will be instantiated
// and destroyed along with the selection. EditorTool.targets will contain the selected objects matching the type.
[EditorTool("Platform Tool", typeof(Platform))]
class PlatformTool : EditorTool, IDrawSelectedHandles
{
    // Enable or disable preview animation
    bool m_AnimatePlatforms;

    // Global tools (tools that do not specify a target type in the attribute) are lazy initialized and persisted by
    // a ToolManager. Component tools (like this example) are instantiated and destroyed with the current selection.
    void OnEnable()
    {
        // Allocate unmanaged resources or perform one-time set up functions here
    }

    void OnDisable()
    {
        // Free unmanaged resources, state teardown.
    }

    // The second "context" argument accepts an EditorWindow type.
    [Shortcut("Activate Platform Tool", typeof(SceneView), KeyCode.P)]
    static void PlatformToolShortcut()
    {
        if (Selection.GetFiltered<Platform>(SelectionMode.TopLevel).Length > 0)
            ToolManager.SetActiveTool<PlatformTool>();
        else
            Debug.Log("No platforms selected!");
    }

    // Called when the active tool is set to this tool instance. Global tools are persisted by the ToolManager,
    // so usually you would use OnEnable and OnDisable to manage native resources, and OnActivated/OnWillBeDeactivated
    // to set up state. See also `EditorTools.{ activeToolChanged, activeToolChanged }` events.
    public override void OnActivated()
    {
        SceneView.lastActiveSceneView.ShowNotification(new GUIContent("Entering Platform Tool"), .1f);
    }

    // Called before the active tool is changed, or destroyed. The exception to this rule is if you have manually
    // destroyed this tool (ex, calling `Destroy(this)` will skip the OnWillBeDeactivated invocation).
    public override void OnWillBeDeactivated()
    {
        SceneView.lastActiveSceneView.ShowNotification(new GUIContent("Exiting Platform Tool"), .1f);
    }

    // Equivalent to Editor.OnSceneGUI.
    public override void OnToolGUI(EditorWindow window)
    {
        if (!(window is SceneView sceneView))
            return;

        Handles.BeginGUI();
        using (new GUILayout.HorizontalScope())
        {
            using (new GUILayout.VerticalScope(EditorStyles.helpBox))
            {
                m_AnimatePlatforms = EditorGUILayout.Toggle("Animate Platforms", m_AnimatePlatforms);
                // To animate platforms we need the Scene View to repaint at fixed intervals, so enable `alwaysRefresh`
                // and scene FX (need both for this to work). In older versions of Unity this is called `materialUpdateEnabled`
                sceneView.sceneViewState.alwaysRefresh = m_AnimatePlatforms;
                if (m_AnimatePlatforms && !sceneView.sceneViewState.fxEnabled)
                    sceneView.sceneViewState.fxEnabled = true;

                if (GUILayout.Button("Snap to Path"))
                    foreach (var obj in targets)
                        if (obj is Platform platform)
                            platform.SnapToPath((float)EditorApplication.timeSinceStartup);
            }

            GUILayout.FlexibleSpace();
        }
        Handles.EndGUI();

        foreach (var obj in targets)
        {
            if (!(obj is Platform platform))
                continue;

            if (m_AnimatePlatforms && Event.current.type == EventType.Repaint)
                platform.SnapToPath((float)EditorApplication.timeSinceStartup);

            EditorGUI.BeginChangeCheck();
            var start = Handles.PositionHandle(platform.start, Quaternion.identity);
            var end = Handles.PositionHandle(platform.end, Quaternion.identity);
            if (EditorGUI.EndChangeCheck())
            {
                Undo.RecordObject(platform, "Set Platform Destinations");
                platform.start = start;
                platform.end = end;
            }
        }
    }

    // IDrawSelectedHandles interface allows tools to draw gizmos when the target objects are selected, but the tool
    // has not yet been activated. This allows you to keep MonoBehaviour free of debug and gizmo code.
    public void OnDrawHandles()
    {
        foreach (var obj in targets)
        {
            if (obj is Platform platform)
                Handles.DrawLine(platform.start, platform.end, 6f);
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [gridSnapEnabled](EditorTools.EditorTool-gridSnapEnabled.md) | Use this property to allow the current EditorTool to enable or disable grid snapping. |
| [isHidden](EditorTools.EditorTool-isHidden.md) | Returns true if the custom editor tool is hidden. Returns false otherwise. The Editor doesn't display hidden tools in the Scene view's Tools overlay. |
| [target](EditorTools.EditorTool-target.md) | The object being inspected. |
| [targets](EditorTools.EditorTool-targets.md) | An array of the objects being inspected. |
| [toolbarIcon](EditorTools.EditorTool-toolbarIcon.md) | The icon and tooltip for this custom editor tool. If this function is not implemented, the toolbar displays the Inspector icon for the target type. If no target type is defined, the toolbar displays the Tool Mode icon. |

### Public Methods

| Method | Description |
| --- | --- |
| [IsAvailable](EditorTools.EditorTool.IsAvailable.md) | Checks whether the custom editor tool is available based on the state of the editor. Unavailable tools are displayed as disabled in the Scene view's Tools overlay. |
| [OnActivated](EditorTools.EditorTool.OnActivated.md) | Invoked after this EditorTool becomes the active tool. |
| [OnToolGUI](EditorTools.EditorTool.OnToolGUI.md) | Use this method to implement a custom editor tool. |
| [OnWillBeDeactivated](EditorTools.EditorTool.OnWillBeDeactivated.md) | Invoked before this EditorTool stops being the active tool. |
| [PopulateMenu](EditorTools.EditorTool.PopulateMenu.md) | Adds menu items to Scene view context menu. |
| [SetHidden](EditorTools.EditorTool.SetHidden.md) | Set the hidden state of a custom editor tool. The Editor doesn't display hidden tools in the Scene view's Tools overlay. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Static Methods

| Method | Description |
| --- | --- |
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
| [Awake](ScriptableObject.Awake.md) | Called when an instance of ScriptableObject is created. |
| [OnDestroy](ScriptableObject.OnDestroy.md) | This function is called when the scriptable object will be destroyed. |
| [OnDisable](ScriptableObject.OnDisable.md) | This function is called when the scriptable object goes out of scope. |
| [OnEnable](ScriptableObject.OnEnable.md) | This function is called when the object is loaded. |
| [OnValidate](ScriptableObject.OnValidate.md) | Editor-only function that Unity calls when the script is loaded or a value changes in the Inspector. |
| [Reset](ScriptableObject.Reset.md) | Reset to default values. |
