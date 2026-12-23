---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow.HasOpenInstances.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow.HasOpenInstances.html"
source_sha256: 84292b75cf6df0a4baa37b57a392f6e83ec3b63a43d131135daab1f47c221e60
---

# [EditorWindow](EditorWindow.md).HasOpenInstances

## Declaration

```csharp
public static bool HasOpenInstances();
```

### Parameters

| Parameter | Description |
| --- | --- |
| windowType | The type of the window. Must derive from [EditorWindow](EditorWindow.md). |

### Returns

**bool**
Returns true if an [EditorWindow](EditorWindow.md), matching the specified type, is open. Returns false otherwise.

### Description

Checks if an editor window is open.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEngine.UIElements;

public class HasOpenInstancesExample : EditorWindow
{
    [MenuItem("Examples/Has Open Instances")]
    static void Init()
    {
        var window = EditorWindow.GetWindow<HasOpenInstancesExample>();
        window.Show();
    }

    [MenuItem("Examples/Close Open Instances")]
    static void Close()
    {
        // Check if any window of type HasOpenInstancesExample is open.
        if (EditorWindow.HasOpenInstances<HasOpenInstancesExample>())
        {
            var window = EditorWindow.GetWindow(typeof(HasOpenInstancesExample));
            window.Close();
        }
    }

    void CreateGUI()
    {
        var label = new Label("Hello, World!");
        rootVisualElement.Add(label);
    }
}
```
