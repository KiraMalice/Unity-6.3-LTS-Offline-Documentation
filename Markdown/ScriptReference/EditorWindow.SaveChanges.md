---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow.SaveChanges.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow.SaveChanges.html"
source_sha256: 1cafb8c1744e088b4f0cdf9be185cd2aea9a5f26b2f62a3629c7c2a50ad376f2
---

# [EditorWindow](EditorWindow.md).SaveChanges

## Declaration

```csharp
public void SaveChanges();
```

### Description

Performs a save action on the contents of the window.

Override SaveChanges() when using the [EditorWindow.hasUnsavedChanges](EditorWindow-hasUnsavedChanges.md) property so that a user will not lose unsaved work when a window is closed.
The Editor also calls this method internally when the user closes the window. Once called, the Editor prompts the user to save changes.
When overring the method, be sure to call the base implementation or else the [EditorWindow.hasUnsavedChanges](EditorWindow-hasUnsavedChanges.md) property is not reset to false.
Note, if the Editor has multiple prompts to the user to save their changes, the Editor will call this method as part of a list of changes that need saving.
Unity cancels the save process for all remaining prompts if this method throws an exception. In this case, you will find an error message with the exception message displayed in a dialog box.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEngine.UIElements;

public class UnsavedChangesExampleWindow : EditorWindow
{
    [MenuItem("Examples/Editor Window With Unsaved Changes")]
    static void Init()
    {
        UnsavedChangesExampleWindow window = (UnsavedChangesExampleWindow)EditorWindow.GetWindowWithRect(typeof(UnsavedChangesExampleWindow), new Rect(100, 100, 400, 400));

        window.saveChangesMessage = "This window has unsaved changes. Would you like to save?";
        window.Show();
    }

    void CreateGUI()
    {
        var label = new Label();
        label.text = hasUnsavedChanges ? "I have changes!" : "No changes.";
        rootVisualElement.Add(label);

        var buttonCreate = new Button();
        buttonCreate.text = "Create unsaved changes";
        buttonCreate.clicked += () => {
            hasUnsavedChanges = true;
            Debug.Log($"{this} has unsaved changes!!!");
        };
        rootVisualElement.Add(buttonCreate);

        var buttonSave = new Button();
        buttonSave.text = "Save";
        buttonSave.clicked += () => SaveChanges();
        rootVisualElement.Add(buttonSave);

        var buttonDiscard = new Button();
        buttonDiscard.text = "Discard";
        buttonDiscard.clicked += () => DiscardChanges();
        rootVisualElement.Add(buttonDiscard);
    }

    public override void SaveChanges()
    {
        // Your custom save procedures here

        Debug.Log($"{this} saved successfully!!!");
        base.SaveChanges();
    }

    public override void DiscardChanges()
    {
        // Your custom procedures to discard changes

        Debug.Log($"{this} discarded changes!!!");
        base.DiscardChanges();
    }
}
```
