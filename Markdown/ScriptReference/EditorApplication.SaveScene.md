---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication.SaveScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication.SaveScene.html"
source_sha256: 928ee203b6870e0e81ae4a6ac8600ddca0a07d8b21d1a68501ce3c5830590c19
---

**Method group is Obsolete**

# [EditorApplication](EditorApplication.md).SaveScene

## Declaration

```csharp
Obsolete 


public static bool SaveScene();
```

## Declaration

```csharp
Obsolete 


public static bool SaveScene(string path);
```

## Declaration

```csharp
Obsolete 


public static bool SaveScene(string path,
bool saveAsCopy);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The file path to save at. If empty, the current open Scene will be overwritten, or if never saved before, a save dialog is shown. |
| saveAsCopy | If set to `true`, the Scene will be saved without changing the [currentScene](EditorApplication-currentScene.md) and without clearing the unsaved changes marker. |

### Returns

**bool**
True if the save succeeded, otherwise false.

### Description

Save the open Scene.

All paths are relative to the project folder, such as: "Assets/MyScenes/MyScene.unity".
Folders specified in the path must already exist before calling the function.
If no path is specified, the path of the current open Scene is used, except if it was never saved before, in which case a save dialog is shown.  
  
The function returns `false` if the save failed. This can happen if the specified path is invalid or if the user cancels in the case of a save dialog.  
  
When calling the function, the unsaved changes marker is cleared, just as when saving using the file menu.
(On Windows, the unsaved changes marker is an asterix after the file name in the window title.
On macOS it's a dot inside the red close button of the window.)
When a path is specified, the [currentScene](EditorApplication-currentScene.md) is also changed to be the specified asset.  
  
When `saveAsCopy` is set to `true` however, neither the [currentScene](EditorApplication-currentScene.md) or the unsaved changes marker is changed.  
  
Additional resources: [currentScene](EditorApplication-currentScene.md).  
  
![](../../StaticFiles/ScriptRefImages/SimpleAutoSave.png)  
*Simple Editor Window that saves each 300 seconds the current Scene.*

```csharp
using UnityEngine;
using UnityEditor;

public class SimpleAutoSave : EditorWindow
{
    float saveTime = 300f;
    float nextSave = 0f;

    [MenuItem("Example/Simple autoSave")]
    static void Init()
    {
        SimpleAutoSave window = EditorWindow.GetWindowWithRect<SimpleAutoSave>(new Rect(0, 0, 165, 40), true);
        window.Show();
    }

    void OnGUI()
    {
        EditorGUILayout.LabelField("Save Each:", saveTime + " Secs");
        int timeToSave = (int)(nextSave - EditorApplication.timeSinceStartup);
        EditorGUILayout.LabelField("Next Save:", timeToSave.ToString() + " Sec");
        this.Repaint();

        if (EditorApplication.timeSinceStartup > nextSave)
        {
            string[] path = EditorApplication.currentScene.Split(char.Parse("/"));
            path[path.Length - 1] = "AutoSave_" + path[path.Length - 1];
            EditorApplication.SaveScene(string.Join("/", path), true);
            Debug.Log("Saved Scene");
            nextSave = (int)(EditorApplication.timeSinceStartup + saveTime);
        }
    }
}
```
