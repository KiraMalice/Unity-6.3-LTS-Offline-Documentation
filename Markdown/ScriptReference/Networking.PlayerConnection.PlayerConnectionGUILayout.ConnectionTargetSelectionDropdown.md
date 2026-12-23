---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.PlayerConnection.PlayerConnectionGUILayout.ConnectionTargetSelectionDropdown.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.PlayerConnection.PlayerConnectionGUILayout.ConnectionTargetSelectionDropdown.html"
source_sha256: 033716bc0c7ecd7a68cc5e5df5ebb8df1d8bd0021ae127d1e8e4ea0050e24ffb
---

# [PlayerConnectionGUILayout](Networking.PlayerConnection.PlayerConnectionGUILayout.md).ConnectionTargetSelectionDropdown

## Declaration

```csharp
public static void ConnectionTargetSelectionDropdown(Networking.PlayerConnection.IConnectionState state,
GUIStyle style,
int maxWidth);
```

### Parameters

| Parameter | Description |
| --- | --- |
| state | The state of the connection that the [EditorWindow](EditorWindow.md) displaying the drop-down uses. Use [PlayerConnectionGUIUtility.GetConnectionState](Networking.PlayerConnection.PlayerConnectionGUIUtility.GetConnectionState.md) to get a state in OnEnable. Make sure you dispose of that state in OnDisable to avoid leaking it. |
| style | Define the [GUIStyle](GUIStyle.md) the drop-down button should be drawn in. A default drop-down button will be drawn if non is specified. |
| maxWidth | The maximum width of the dropdown in pixels (optional). |

### Description

Display a drop-down button and menu for the user to choose and establish a connection to a Player.

This is the same control that is used in the toolbars of the [Profiler Window](../Manual/ProfilerWindow.md), [Frame Debugger](../Manual/FrameDebugger.md) or [Console Window](../Manual/Console.md). The drop-down will list all available Players and Editors that your Editor can connect to and that are discoverable. It also offers an entry to directly connect to an IP address.
You need to provide the state of the connection for your [EditorWindow](EditorWindow.md). To get the state, use [PlayerConnectionGUIUtility.GetConnectionState](Networking.PlayerConnection.PlayerConnectionGUIUtility.GetConnectionState.md) in OnEnable. Make sure you dispose of the state in OnDisable of the [EditorWindow](EditorWindow.md) you use it in to avoid leaking it.  
  
This class currently only works for the connection that the Profiling tools and the Console use. In a future release this will work with [PlayerConnection](Networking.PlayerConnection.PlayerConnection.md).

```csharp
using UnityEngine;
using UnityEngine.Profiling;
using UnityEditor;
using UnityEngine.Networking.PlayerConnection;
using UnityEditor.Networking.PlayerConnection;

public class MyWindow : EditorWindow
{
    // The state can survive for the life time of the EditorWindow so it's best to store it here and just renew/dispose of it in OnEnable and OnDisable, rather than fetching repeatedly it in OnGUI.
    IConnectionState attachProfilerState;

    [MenuItem("Window/My Window")]
    static void Init()
    {
        MyWindow window = (MyWindow)GetWindow(typeof(MyWindow));
        window.Show();
    }

    private void OnEnable()
    {
        // The state of the connection is not getting serialized and needs to be disposed of.
        // Therefore, it's recommended to fetch it in OnEnable and call Dispose() on it in OnDisable.
        attachProfilerState = PlayerConnectionGUIUtility.GetConnectionState(this, OnConnected);
    }

    private void OnConnected(string player)
    {
        Debug.Log(string.Format("MyWindow connected to {0}", player));
    }

    private void OnGUI()
    {
        // Draw a toolbar across the top of the window and draw the drop-down in the toolbar drop-down style too
        EditorGUILayout.BeginHorizontal(EditorStyles.toolbar);
        PlayerConnectionGUILayout.ConnectionTargetSelectionDropdown(attachProfilerState, EditorStyles.toolbarDropDown);

        switch (attachProfilerState.connectedToTarget)
        {
            case ConnectionTarget.None:
                //This case can never happen within the Editor, since the Editor will always fall back onto a connection to itself.
                break;
            case ConnectionTarget.Player:
                Profiler.enabled = GUILayout.Toggle(Profiler.enabled, string.Format("Profile the attached Player ({0})", attachProfilerState.connectionName), EditorStyles.toolbarButton);
                break;
            case ConnectionTarget.Editor:
                // The name of the Editor or the PlayMode Player would be "Editor" so adding the connectionName here would not add anything.
                Profiler.enabled = GUILayout.Toggle(Profiler.enabled, "Profile the Player in the Editor", EditorStyles.toolbarButton);
                break;
            default:
                break;
        }
        EditorGUILayout.EndHorizontal();
    }

    private void OnDisable()
    {
        // Remember to always dispose of the state!
        attachProfilerState.Dispose();
    }
}
```

Also see [PlayerConnectionGUI.ConnectionTargetSelectionDropdown](Networking.PlayerConnection.PlayerConnectionGUI.ConnectionTargetSelectionDropdown.md) for manual positioning as well as [PlayerConnectionGUIUtility.GetConnectionState](Networking.PlayerConnection.PlayerConnectionGUIUtility.GetConnectionState.md) and [IConnectionState](Networking.PlayerConnection.IConnectionState.md) for details of the state handling for this UI control.
