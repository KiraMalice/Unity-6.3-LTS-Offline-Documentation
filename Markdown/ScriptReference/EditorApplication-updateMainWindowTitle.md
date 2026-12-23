---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication-updateMainWindowTitle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication-updateMainWindowTitle.html"
source_sha256: 72f27adc8ed9d399138b38b2bfbb6abbae734a73e151e47df13dd97e61a88665
---

# [EditorApplication](EditorApplication.md).updateMainWindowTitle

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | Title description. |

### Description

Register a custom callback to specify how the Unity Editor title can be generated. Unity will trigger this callback when a new scene is loaded , when Unity starts or when [EditorApplication.UpdateMainWindowTitle](EditorApplication.UpdateMainWindowTitle.md) is called.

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
