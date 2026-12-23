---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication-applicationPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication-applicationPath.html"
source_sha256: b592c15f6c8d07154c6083b0b1f48e71e1bbe3d889a85dc0fb03bfe3ca8a7236
---

# [EditorApplication](EditorApplication.md).applicationPath

## Declaration

```csharp
public static string applicationPath;
```

### Description

Gets the path to the Unity Editor application. (Read Only)

The path to the Unity Editor can vary depending on your configuration. If you installed the 2021.3 Editor from the Hub on Windows, you might have a path like this: `C:/Program Files/Unity/Hub/Editor/2021.3.10f1/Editor/Unity.exe`. Additional resources: [applicationContentsPath](EditorApplication-applicationContentsPath.md).

```csharp
// Display file system location where the Unity
// executable is stored.

using UnityEditor;
using UnityEngine;

public class ApplicationPathExample
{
    // Create a menu item called "Location of Unity application" in the "Examples" menu.
    // In the Editor, click on "Location of Unity Application" in the menu to display the path to the Unity executable in the Console.
    [MenuItem("Examples/Location of Unity application")]
    static void AppPath()
    {
        Debug.Log(EditorApplication.applicationPath);
    }
}
```
