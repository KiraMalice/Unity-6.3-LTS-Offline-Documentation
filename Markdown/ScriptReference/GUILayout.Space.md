---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.Space.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.Space.html"
source_sha256: a46fd21fd1a3653323cfc7b39800dc3be4216aebb3b43be005992df17584eb10
---

# [GUILayout](GUILayout.md).Space

## Declaration

```csharp
public static void Space(float pixels);
```

### Description

Insert a space in the current layout group.

The direction of the space is dependent on the layout group you're currently in when issuing the command. If in a vertical group, the space will be vertical.
**Note:** This will override the [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md) and [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md)  
  
![](../../StaticFiles/ScriptRefImages/GUILayoutSpace.png)  
*Space of 20px between two buttons.*

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void OnGUI()
    {
        GUILayout.Button("I'm the first button");

        // Insert 20 pixels of space between the 2 buttons.
        GUILayout.Space(20);

        GUILayout.Button("I'm a bit further down");
    }
}
```

In horizontal groups, the `pixels` are measured horizontally:

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void OnGUI()
    {
        GUILayout.BeginHorizontal();
        GUILayout.Button("I'm the first button");

        // Insert 20 pixels of space between the 2 buttons.
        GUILayout.Space(20);

        GUILayout.Button("I'm the second button");
        GUILayout.EndHorizontal();
    }
}
```

An example that is based on [EditorWindow](EditorWindow.md):

```csharp
using UnityEngine;
using UnityEditor;

// Example of using GUILayout.Space inside an EditorWindow.
// Clicking on the buttons changes the size of the Space.

public class ExampleClass : EditorWindow
{
    [MenuItem("Examples/GUILayout.Space")]
    static void CreateWindow()
    {
        EditorWindow window = GetWindow<ExampleClass>();
        window.Show();
    }

    private float spaceSize = 20.0f;

    void OnGUI()
    {
        if (GUILayout.Button("Button1: Move Button2 down by 2 pixels"))
        {
            spaceSize = spaceSize + 2.0f;
        }

        GUILayout.Space(spaceSize);

        if (GUILayout.Button("Button2: Move up by 1 pixel"))
        {
            spaceSize = spaceSize - 1.0f;
        }
    }
}
```
