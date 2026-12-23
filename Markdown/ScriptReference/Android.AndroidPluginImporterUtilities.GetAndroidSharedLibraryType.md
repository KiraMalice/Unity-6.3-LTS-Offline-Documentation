---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidPluginImporterUtilities.GetAndroidSharedLibraryType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidPluginImporterUtilities.GetAndroidSharedLibraryType.html"
source_sha256: 07c3803dfb499022913a9919a35610642dc9fb4c7d441fa86f64dfb7d8208bfb
---

# [AndroidPluginImporterUtilities](Android.AndroidPluginImporterUtilities.md).GetAndroidSharedLibraryType

## Declaration

```csharp
public static Android.AndroidSharedLibraryType GetAndroidSharedLibraryType(PluginImporter importer);
```

### Returns

**AndroidSharedLibraryType**
Returns the [AndroidSharedLibraryType](Android.AndroidSharedLibraryType.md) that represents the type of content that the shared library contains.

### Description

Gets the type of content that the shared library contains.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Android;

public class SharedLibraryTypes : EditorWindow
{
    const string SharedLibraryPath = "Insert_Path_To_SharedLibrary.so";

    [MenuItem("Examples/SharedLibraryTypes")]
    static void Init()
    {
        SharedLibraryTypes window = (SharedLibraryTypes)EditorWindow.GetWindow(typeof(SharedLibraryTypes), true, "SharedLibraryTypes");
        window.Show();
    }

    void SetFileToBe(AndroidSharedLibraryType type)
    {
        PluginImporter imp = (PluginImporter)PluginImporter.GetAtPath(SharedLibraryPath);
        imp.SetAndroidSharedLibraryType(type);
    }

    void OnGUI()
    {
        if (GUILayout.Button("Set file to be symbol"))
            SetFileToBe(AndroidSharedLibraryType.Symbol);

        if (GUILayout.Button("Set file to be executable"))
            SetFileToBe(AndroidSharedLibraryType.Executable);
    }
}
```
