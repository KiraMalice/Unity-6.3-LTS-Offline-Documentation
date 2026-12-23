---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ApplicationTitleDescriptor-title.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ApplicationTitleDescriptor-title.html"
source_sha256: b23173f7d7ea30ee5c49ada45b9a6b30936457662d601306f45221a3e50f707f
---

# [ApplicationTitleDescriptor](ApplicationTitleDescriptor.md).title

## Declaration

```csharp
public string title;
```

### Description

Setting this field will set the complete editor title without using any of the other fields of [ApplicationTitleDescriptor](ApplicationTitleDescriptor.md).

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
