---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidPluginImporterUtilities.SetAndroidSharedLibraryType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidPluginImporterUtilities.SetAndroidSharedLibraryType.html"
source_sha256: d0d152a5ace1df08c2e00b7b2ef410cb3ca7e697251376735bd3b6ffb10e5d21
---

# [AndroidPluginImporterUtilities](Android.AndroidPluginImporterUtilities.md).SetAndroidSharedLibraryType

## Declaration

```csharp
public static void SetAndroidSharedLibraryType(PluginImporter importer,
Android.AndroidSharedLibraryType type);
```

### Description

Sets the type of content that the shared library contains.

This is only applicable for plugins that use the `.so` file extension.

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
