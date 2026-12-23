---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.AssetImporterEditor.ApplyRevertGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.AssetImporterEditor.ApplyRevertGUI.html"
source_sha256: 900aa83e1e79e0ed111be099b44454199601e1b9461b1f191f28a7a84724e0fb
---

# [AssetImporterEditor](AssetImporters.AssetImporterEditor.md).ApplyRevertGUI

## Declaration

```csharp
protected void ApplyRevertGUI();
```

### Description

Adds 'Apply' and 'Revert' buttons to the Editor.

Call this method from the OnInspectorGUI event handler, because this is where the Apply/Revert buttons are placed in the Editor.
You can't override this method but you can inject custom behavior by re-implementing OnApplyRevertGUI event handler method.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.AssetImporters;

public class ExampleScript : ScriptedImporterEditor
{
    public override void OnInspectorGUI()
    {
        serializedObject.Update();

        // Draw custom GUI

        serializedObject.ApplyModifiedProperties();

        ApplyRevertGUI();
    }
}
```

The following example adds Apply and Revert buttons if you're using UI Toolkit to implement AssetImporterEditor:

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.AssetImporters;
using UnityEngine.UIElements;

public class ExampleScript : ScriptedImporterEditor
{
    public override VisualElement CreateInspectorGUI()
    {
        var root = new VisualElement();

        var applyRevertGUI = new IMGUIContainer(ApplyRevertGUI);
        root.Add(applyRevertGUI);
        
        return root;
    }
}
```
