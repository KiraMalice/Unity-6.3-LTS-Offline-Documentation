---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow.ShowModalUtility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow.ShowModalUtility.html"
source_sha256: d321184613895cb638c80efdf30ef956b78aa109f627082f9450a31adb23b1e6
---

# [EditorWindow](EditorWindow.md).ShowModalUtility

## Declaration

```csharp
public void ShowModalUtility();
```

### Description

Shows the EditorWindow as a floating modal window.

You cannot interact with the Editor while the utility window is opened. The [EditorWindow.ShowModalUtility](EditorWindow.ShowModalUtility.md) window is never hidden by the Editor. You cannot dock the utility window to the Editor.  
  
Utility windows are always in front of normal Unity windows. The utility window is hidden when the user switches from Unity to another application.  
  
**Note:** You do not need to use [EditorWindow.GetWindow](EditorWindow.GetWindow.md) before you use this function to show the window.

```csharp
// Simple script that randomizes the rotation of the selected GameObjects.

using UnityEditor;
using UnityEngine;
using UnityEngine.UIElements;

public class RandomizeInSelection : EditorWindow
{
    System.Random random = new System.Random();
    public float rotationAmount;
    public string selected = "";

    [MenuItem("Examples/Randomize Objects")]
    static void Init()
    {
        RandomizeInSelection window =
            EditorWindow.GetWindow<RandomizeInSelection>(true, "Randomize Objects");
        window.ShowModalUtility();
    }

    void CreateGUI()
    {
        var label = new Label("Select an object and click the Randomize! button");
        rootVisualElement.Add(label);

        var randomizeButton = new Button();
        randomizeButton.text = "Randomize!";
        randomizeButton.clicked += () => RandomizeSelected();
        rootVisualElement.Add(randomizeButton);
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
