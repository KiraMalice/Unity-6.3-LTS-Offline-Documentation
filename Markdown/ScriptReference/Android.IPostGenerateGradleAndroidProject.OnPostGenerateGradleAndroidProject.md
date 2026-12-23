---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.IPostGenerateGradleAndroidProject.OnPostGenerateGradleAndroidProject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.IPostGenerateGradleAndroidProject.OnPostGenerateGradleAndroidProject.html"
source_sha256: 0d517aafc7a18506e427e398133baa967f3966f78bc2dd65cbfd9d59bf805f7b
---

# [IPostGenerateGradleAndroidProject](Android.IPostGenerateGradleAndroidProject.md).OnPostGenerateGradleAndroidProject

## Declaration

```csharp
public void OnPostGenerateGradleAndroidProject(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The path to the root of the Unity library Gradle project. Note: when exporting the project, this parameter holds the path to the Unity library in the folder specified for export. |

### Description

Implement this function to receive a callback after the Android Gradle project is generated and before the build process begins.

Use this function to modify the generated Gradle files before the build process begins.  
  
Common uses include modifying the Android manifest file and changing the Gradle build files of the generated project. The manifest file is located at `src/main/AndroidManifest.xml` in the folder that `path` points to. For more information on the methods available to modify Gradle project files, refer to [Modify the Gradle project files for a Unity application](../Manual/android-modify-gradle-project-files-methods.md).  
  
**Note**: To compile the script for this function as an Editor script and prevent any compilation errors related to the `UnityEditor.Android` namespace, use one of these methods:

- Place the script in the `Assets/Editor` folder of your project.
- [Create an assembly definition file](../Manual/assembly-definitions-creating.md#create-editor-assembly) that allows you to place the script in any folder of your project.

```csharp
using UnityEditor;
using UnityEditor.Android;
using UnityEngine;

class MyCustomBuildProcessor : IPostGenerateGradleAndroidProject
{
    public int callbackOrder { get { return 0; } }
    public void OnPostGenerateGradleAndroidProject(string path)
    {
        Debug.Log("MyCustomBuildProcessor.OnPostGenerateGradleAndroidProject at path " + path);
    }
}
```
