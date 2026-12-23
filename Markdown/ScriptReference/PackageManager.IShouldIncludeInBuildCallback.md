---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.IShouldIncludeInBuildCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.IShouldIncludeInBuildCallback.html"
source_sha256: 7d9dfa52a9db6ef9088f3919d7ca2ca590dba9a2a7fc1f24b06206d366b72797
---

**Method group is Obsolete**

# IShouldIncludeInBuildCallback

interface in
UnityEditor.PackageManager

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
Obsolete
```

### Description

Interface used by the Package Manager to request build information about packages.

During a build, the ShouldIncludeInBuild method is invoked on each managed plugin (DLL) inside the package whose name is PackageName.  
  
Register your implementation with the Package Manager using BuildUtilities.RegisterShouldIncludeInBuildCallback. You can register only one implementation of this interface per package.  
  
Consider using [PluginImporter.SetIncludeInBuildDelegate](PluginImporter.SetIncludeInBuildDelegate.md) for a simpler alternative.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.PackageManager;

[ExecuteInEditMode]
public class BuildCallbackExample : MonoBehaviour
{
    void Start()
    {
        Debug.Log("IShouldIncludeInBuildCallback example...");
        TestPluginInclusion();
    }

    void TestPluginInclusion()
    {
        var callback = new CustomPackageBuildCallback();
        
        Debug.Log($"Checking plugins for package: {callback.PackageName}");

        // Test with different plugin paths
        CheckPlugin(callback, "/Packages/com.mycompany.mypackage/Runtime/MyPlugin.dll");
        CheckPlugin(callback, "/Packages/com.mycompany.mypackage/Editor/MyEditorPlugin.dll");
    }

    void CheckPlugin(IShouldIncludeInBuildCallback callback, string pluginPath)
    {
        bool include = callback.ShouldIncludeInBuild(pluginPath);
        Debug.Log($"Include plugin {pluginPath}: {include}");
    }
}

public class CustomPackageBuildCallback : IShouldIncludeInBuildCallback
{
    public string PackageName => "com.mycompany.mypackage";

    public bool ShouldIncludeInBuild(string path)
    {
        // Example: Include only plugins with "Runtime" in their path
        return path.Contains("Runtime");
    }
}
```

**Related information**
  
  
[PluginImporter.SetIncludeInBuildDelegate](PluginImporter.SetIncludeInBuildDelegate.md)
