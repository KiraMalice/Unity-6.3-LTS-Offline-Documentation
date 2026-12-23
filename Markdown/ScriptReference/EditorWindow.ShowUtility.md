---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow.ShowUtility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow.ShowUtility.html"
source_sha256: 363998edc2c6467b5d244a0afe16b7aee1ead4b19d12171f3f0b3f8a1bc9252e
---

# [EditorWindow](EditorWindow.md).ShowUtility

## Declaration

```csharp
public void ShowUtility();
```

### Description

Show the EditorWindow as a floating utility window.

When the utility window loses focus it remains on top of the new active window. This means
the [EditorWindow.ShowUtility](EditorWindow.ShowUtility.md) window is never hidden by the Unity editor. It is, however, not
dockable to the editor.  
  
Utility windows will always be in front of normal Unity windows. It will be hidden when
the user switches from Unity to another application.  
  
**Note:** You do not need to use [EditorWindow.GetWindow](EditorWindow.GetWindow.md) before using this function to show the window.

```csharp
// Simple script that randomizes the rotation of the selected GameObjects.

using UnityEditor;
using UnityEngine;
using UnityEngine.UIElements;

public class RandomizeInSelectionShowUtility : EditorWindow
{
    System.Random random = new System.Random();
    public float rotationAmount;
    public string selected = "";

    [MenuItem("Examples/Randomize Objects")]
    static void Init()
    {
        RandomizeInSelectionShowUtility window =
            EditorWindow.GetWindow<RandomizeInSelectionShowUtility>(true, "Randomize Objects");
        window.ShowUtility();
    }

    void CreateGUI()
    {
        var label = new Label("Selected an object and click Randomize!");
        rootVisualElement.Add(label);

        var buttonRandomize = new Button();
        buttonRandomize.text = "Randomize!";
        buttonRandomize.clicked += () => RandomizeSelected();
        rootVisualElement.Add(buttonRandomize);
    }

    void RandomizeSelected()
    {
        foreach (var transform in Selection.transforms)
        {
            Quaternion rotation = Random.rotation;
            rotationAmount = (float)random.NextDouble();
            transform.localRotation = Quaternion.Slerp(transform.localRotation, rotation, rotationAmount);
        }
    }
}
```
