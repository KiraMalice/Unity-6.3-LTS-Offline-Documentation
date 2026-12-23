---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.AssetImporterEditor.OnApplyRevertGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.AssetImporterEditor.OnApplyRevertGUI.html"
source_sha256: 37865bfb9f62928e128ae07b85dd600cdeb9905ff4b55ab1685469cd794b5d7a
---

# [AssetImporterEditor](AssetImporters.AssetImporterEditor.md).OnApplyRevertGUI

## Declaration

```csharp
protected bool OnApplyRevertGUI();
```

### Returns

**bool**
Returns true if the new settings were successfully applied.

### Description

Process the 'Apply' and 'Revert' buttons.

This is called by ApplyRevertGUI to place and handle the 'Apply' and 'Revert' buttons.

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

    private bool CanApply()
    {
        // Add custom checks that make sure the Importer is in a valid state to be applied.
        return false;
    }

    protected virtual bool OnApplyRevertGUI()
    {
        using (new EditorGUI.DisabledScope(!HasModified()))
        {
            RevertButton();
            using (new EditorGUI.DisabledScope(!CanApply()))
            {
                return ApplyButton();
            }
        }
    }
}
```
