---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ApplicationTitleDescriptor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ApplicationTitleDescriptor.html"
source_sha256: 62454764abaee4999b23b8d0e5cdda41ed9c4f6f26b96bc5681529ce7ed816b2
---

# ApplicationTitleDescriptor

class in
UnityEditor

## Declaration

```csharp

```

### Description

Utility class containing all the information necessary to format Unity Editor main window title. All the various fields are concatenated to create a fully formed title. If only [ApplicationTitleDescriptor.title](ApplicationTitleDescriptor-title.md) is provided, this will become the complete title.

See also: [EditorApplication.updateMainWindowTitle](EditorApplication-updateMainWindowTitle.md).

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

### Properties

| Property | Description |
| --- | --- |
| [activeSceneName](ApplicationTitleDescriptor-activeSceneName.md) | Unity active scene. |
| [codeCoverageEnabled](ApplicationTitleDescriptor-codeCoverageEnabled.md) | Is code coverage enabled. |
| [projectName](ApplicationTitleDescriptor-projectName.md) | Current project name. |
| [targetName](ApplicationTitleDescriptor-targetName.md) | What is the runtime target for a Unity build. |
| [title](ApplicationTitleDescriptor-title.md) | Setting this field will set the complete editor title without using any of the other fields of ApplicationTitleDescriptor. |
| [unityProductName](ApplicationTitleDescriptor-unityProductName.md) | Unity version name in the form of: Unity <number> <release stream (optional)>. |
| [unityVersion](ApplicationTitleDescriptor-unityVersion.md) | Unity version number. |
