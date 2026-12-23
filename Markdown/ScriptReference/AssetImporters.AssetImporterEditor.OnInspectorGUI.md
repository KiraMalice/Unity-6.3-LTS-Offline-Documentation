---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.AssetImporterEditor.OnInspectorGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.AssetImporterEditor.OnInspectorGUI.html"
source_sha256: c0f7eedd638b365d6eeaa3bd32e4e9eaca8a2e982ef158de3bbc2e72166ea88f
---

# [AssetImporterEditor](AssetImporters.AssetImporterEditor.md).OnInspectorGUI

## Declaration

```csharp
public void OnInspectorGUI();
```

### Description

Override this method to create your own Inpsector GUI for a ScriptedImporter.

For the OnInspectorGUI Undo/Redo and cancel feature to work in the Inspector, you must either call ApplyRevertGUI or override needsApplyRevert to return false.  
  
Example of an InspectorGUI using ApplyRevertGUI:

```csharp
using UnityEditor;
using UnityEditor.AssetImporters;
using UnityEngine;

public class CustomInspector : ScriptedImporterEditor
{
    SerializedProperty myProperty;

    public override void OnEnable()
    {
        base.OnEnable();

        myProperty = serializedObject.FindProperty("m_MyProperty");
    }

    public override void OnInspectorGUI()
    {
        serializedObject.Update();

        EditorGUILayout.PropertyField(myProperty);

        serializedObject.ApplyModifiedProperties();

        ApplyRevertGUI();
    }
}
```

Example of an InspectorGUI where the user cannot change anything and does not require an ApplyRevertGUI:

```csharp
using UnityEditor;
using UnityEditor.AssetImporters;
using UnityEngine;

public class CustomInspector : ScriptedImporterEditor
{
    SerializedProperty myProperty;

    public override void OnEnable()
    {
        base.OnEnable();

        myProperty = serializedObject.FindProperty("m_MyProperty");
    }

    protected override bool needsApplyRevert => false;

    public override void OnInspectorGUI()
    {
        serializedObject.Update();

        EditorGUILayout.LabelField(myProperty.displayName, myProperty.stringValue);

        serializedObject.ApplyModifiedProperties();
    }
}
```
