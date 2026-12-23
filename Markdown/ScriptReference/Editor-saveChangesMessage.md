---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Editor-saveChangesMessage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Editor-saveChangesMessage.html"
source_sha256: 282679d6ab07d1b9e143501fabfef55505ff63896a9af7d3623f0cc6a61b676c
---

# [Editor](Editor.md).saveChangesMessage

## Declaration

```csharp
public string saveChangesMessage;
```

### Description

The message that displays to the user if they are prompted to save.

Set saveChangesMessage in a derived class to prevent users from accidentally losing unsaved work. For saveChangesMessage to work, you must use it with [Editor.hasUnsavedChanges](Editor-hasUnsavedChanges.md) and override the [Editor.SaveChanges](Editor.SaveChanges.md) method.
This message shows exactly as you have written it. This message presents to users who have unsaved changes, if they attempt to close the Inspector, change Selection or enter Playmode.
The save changes message might combine with other messages from other editors. This occurs if there are multiple editors that have unsaved changes.

```csharp
using UnityEngine;
using UnityEditor;

[CreateAssetMenu]
public class UnsavedChangesExampleSO : ScriptableObject
{}

[CustomEditor(typeof(UnsavedChangesExampleSO))]
public class UnsavedChangesExampleEditor : UnityEditor.Editor
{
    void OnEnable()
    {
        saveChangesMessage = "This editor has unsaved changes. Would you like to save?";
    }

    void OnInspectorGUI()
    {
        saveChangesMessage = EditorGUILayout.TextField(saveChangesMessage);

        EditorGUILayout.LabelField(hasUnsavedChanges ? "I have changes!" : "No changes.", EditorStyles.wordWrappedLabel);
        EditorGUILayout.LabelField("Try to change selection.");

        using (new EditorGUI.DisabledScope(hasUnsavedChanges))
        {
            if (GUILayout.Button("Create unsaved changes"))
                hasUnsavedChanges = true;
        }

        using (new EditorGUI.DisabledScope(!hasUnsavedChanges))
        {
            if (GUILayout.Button("Save"))
                SaveChanges();

            if (GUILayout.Button("Discard"))
                DiscardChanges();
        }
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
