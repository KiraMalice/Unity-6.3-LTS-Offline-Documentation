---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication.UpdateMainWindowTitle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication.UpdateMainWindowTitle.html"
source_sha256: 316b9666527c3bfff739806e5aa176d78b5c5e80593ce0033b6fe8676d4e109b
---

# [EditorApplication](EditorApplication.md).UpdateMainWindowTitle

## Declaration

```csharp
public static void UpdateMainWindowTitle();
```

### Description

Force Unity Editor to update its window title. This function is automatically called when a new scene is loaded or when the editor starts. A user having register a callback on [EditorApplication.updateMainWindowTitle](EditorApplication-updateMainWindowTitle.md) can call this function to force an update of the title.

```csharp
using UnityEditor;
using UnityEngine;

public class WindowTitleExample
{
    private static void CustomTitleBar(ApplicationTitleDescriptor desc)
    {
        desc.title = $"My Editor Custom Title version: {Random.value}";
    }

    [MenuItem("Test/Setup custom title bar")]
    static void Setup()
    {
        EditorApplication.updateMainWindowTitle -= CustomTitleBar;
        // This callback will be triggered when a new scene is loaded or when Unity starts.
        EditorApplication.updateMainWindowTitle += CustomTitleBar;
        EditorApplication.UpdateMainWindowTitle();
    }
}
```
