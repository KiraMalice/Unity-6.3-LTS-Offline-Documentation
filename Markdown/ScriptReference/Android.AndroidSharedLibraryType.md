---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidSharedLibraryType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidSharedLibraryType.html"
source_sha256: daddeb317585a0f9a08dd7c474b3d6fb42b459e7e113e3449c8a8bb24c5f8f7e
---

# AndroidSharedLibraryType

enumeration

## Declaration

```csharp

```

### Description

Options for the type of content that a shared library contains.

```csharp
using UnityEditor;
using UnityEditor.Android;
using UnityEngine;

public class AndroidSharedLibraryTypeExample
{
    [MenuItem("Tools/Configure Libraries")]
    static void ConfigureLibraries()
    {
        // Set library type as executable
        SetLibraryType("Assets/Plugins/Android/libs/arm64-v8a/testLib.so", 
            AndroidSharedLibraryType.Executable);
        
        // Set library type as symbol
        SetLibraryType("Assets/Plugins/Android/symbols/arm64-v8a/testLib.sym.so", 
            AndroidSharedLibraryType.Symbol);
    }
    
    static void SetLibraryType(string path, AndroidSharedLibraryType type)
    {
        var importer = AssetImporter.GetAtPath(path) as PluginImporter;
        
        if (importer != null)
        {
            // Set the Android shared library type
            importer.SetAndroidSharedLibraryType(type);
            importer.SaveAndReimport();
            Debug.Log($"Set {path} as {type}");
        }
        else
        {
            Debug.Log($"Plug-in not found at {path}. Cannot set the Android shared library type");
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [Executable](Android.AndroidSharedLibraryType.Executable.md) | The shared library contains executable code and can optionally include debug symbols. |
| [Symbol](Android.AndroidSharedLibraryType.Symbol.md) | The shared library contains Android symbols that translate active memory addresses into information you can use, like a method name. |
