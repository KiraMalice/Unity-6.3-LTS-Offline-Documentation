---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.OpenFolderPanel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.OpenFolderPanel.html"
source_sha256: 993ae4431db6490761e030bf34e2f6d0fe7bbb08d919ad6982191c2a9ae9c108
---

# [EditorUtility](EditorUtility.md).OpenFolderPanel

## Declaration

```csharp
public static string OpenFolderPanel(string title,
string folder,
string defaultName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| title | The text to display in the title bar of the dialog window. |
| folder | The default file directory that this dialog opens. This parameter is relative to the project directory. For example, "Assets" displays the Assets directory when this dialog opens. |
| defaultName | The default name to name the folder. Can be an empty string. |

### Returns

**string**
The fully qualified path to a folder.

### Description

Displays the "open folder" dialog and returns the selected path name.

Additional resources: [OpenFilePanel](EditorUtility.OpenFilePanel.md), [SaveFolderPanel](EditorUtility.SaveFolderPanel.md) functions.

```csharp
using UnityEditor;
using System.IO;

public class OpenFolderPanelExample : EditorWindow
{
    [MenuItem("Example/Load Textures To Folder")]
    static void Apply()
    {
        string path = EditorUtility.OpenFolderPanel("Load png Textures", "", "");
        string[] files = Directory.GetFiles(path);

        foreach (string file in files)
            if (file.EndsWith(".png"))
                File.Copy(file, EditorApplication.currentScene);
    }
}
```
