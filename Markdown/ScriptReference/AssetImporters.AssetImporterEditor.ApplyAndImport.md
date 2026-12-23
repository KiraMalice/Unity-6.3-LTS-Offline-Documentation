---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.AssetImporterEditor.ApplyAndImport.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.AssetImporterEditor.ApplyAndImport.html"
source_sha256: 46e888fc448216dff449f32d3e9eb2a207619e507e11fc1fb42f1393f3305d35
---

**Method group is Obsolete**

# [AssetImporterEditor](AssetImporters.AssetImporterEditor.md).ApplyAndImport

## Declaration

```csharp
Obsolete 


protected void ApplyAndImport();
```

### Description

Saves the changes from the editor UI to the settings object and imports the asset.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.AssetImporters;

public class ExampleScript : AssetImporterEditor
{
    public void OnInspectorGUI()
    {
        serializedObject.Update();

        // Draw custom GUI

        serializedObject.ApplyModifiedProperties();

        ApplyRevertGUI();
    }

    protected virtual bool OnApplyRevertGUI()
    {
        using (new EditorGUI.DisabledScope(!HasModified()))
        {
            bool applied;

            RevertButton();
            applied = ApplyButton();

            if (GUILayout.Button("Apply And Generate Other Files..."))
            {
                // Apply first to make sure the importer settings are up-to-date
                Apply();

                // Generate a bunch of new files for each importer
                foreach (AssetImporter importer in targets)
                {
                    var path = importer.assetPath;
                    // Do create files based on the path.
                }

                ApplyAndImport();
                applied = true;
            }
            return applied;
        }
    }
}
```
