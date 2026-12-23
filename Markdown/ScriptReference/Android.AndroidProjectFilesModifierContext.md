---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidProjectFilesModifierContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidProjectFilesModifierContext.html"
source_sha256: a62324986fdbf41e0cb42667fc1915e16bc4c9126744c31e16cd2a8cdea1c865
---

# AndroidProjectFilesModifierContext

class in
UnityEditor.Android

## Declaration

```csharp

```

### Description

Represents a container that specifies additional dependencies and additional outputs for `AndroidProjectFilesModifier`.

```csharp
using System.IO;
using Unity.Android.Gradle;
using UnityEditor;
using UnityEditor.Android;
using UnityEngine;

public class ModifyProjectScript : AndroidProjectFilesModifier
{
    private string _myLibBuildGradle = Path.Combine("unityLibrary", "customPlugin", "build.gradle");
    public override AndroidProjectFilesModifierContext Setup()
    {
        var projectFilesContext = new AndroidProjectFilesModifierContext();
        // Tell the build system to expect a file to be produced in <gradleProject>/unityLibrary/customPlugin/build.gradle
        projectFilesContext.Outputs.AddBuildGradleFile(_myLibBuildGradle);

        // Tell the build system that it should run OnModifyAndroidProjectFiles if MyConfig.json has changes since the last build
        projectFilesContext.Dependencies.DependencyFiles = new[]
        {
            "Assets/MyConfig.json"
        };

        // Tell the build system to copy the directory to the Gradle project
        projectFilesContext.AddDirectoryToCopy("Assets/DirectoryToCopy", "destinationName");

        // Pass some data/properties from the Editor to the OnModifyAndroidProjectFiles callback
        projectFilesContext.SetData("companyName", PlayerSettings.companyName);
        // Data can be any serializable object
        projectFilesContext.SetData<Vector2>("cursorHotspot", PlayerSettings.cursorHotspot);

        return projectFilesContext;
    }

    public override void OnModifyAndroidProjectFiles(AndroidProjectFiles projectFiles)
    {
        // Produce an object that will be serialized to <gradleProject>/unityLibrary/customPlugin/build.gradle
        var buildGradleFile = new ModuleBuildGradleFile();
        buildGradleFile.Android.AndroidResources.NoCompress.Set(new []{"someValue"});
        // Set the object that will be serialized to <gradleProject>/unityLibrary/customPlugin/build.gradle
        projectFiles.SetBuildGradleFile(_myLibBuildGradle, buildGradleFile);

        // Do some changes based on MyConfig.json here
        // ...

        // Get the data/properties that were declare in Setup
        var companyName = projectFiles.GetData("companyName");
        var cursorHotspot = projectFiles.GetData<Vector2>("cursorHotspot");
        // Do something based on the data
        // ...
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [Dependencies](Android.AndroidProjectFilesModifierContext.Dependencies.md) | Represents a container that you can use to specify additional dependencies for the AndroidProjectFilesModifier process depends. |
| [Outputs](Android.AndroidProjectFilesModifierContext.Outputs.md) | Represents a container that you can use to specify additional files that will be created in AndroidProjectFilesModifier.OnModifyAndroidProjectFiles. |

### Constructors

| Constructor | Description |
| --- | --- |
| [AndroidProjectFilesModifierContext](Android.AndroidProjectFilesModifierContext-ctor.md) | Container constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddDirectoryAsGuidToCopy](Android.AndroidProjectFilesModifierContext.AddDirectoryAsGuidToCopy.md) | Declare a directory to copy into the Gradle project. |
| [AddDirectoryToCopy](Android.AndroidProjectFilesModifierContext.AddDirectoryToCopy.md) | Declare a directory to copy into the Gradle project. |
| [AddFileAsGuidToCopy](Android.AndroidProjectFilesModifierContext.AddFileAsGuidToCopy.md) | Declare an asset to copy into the Gradle project. |
| [AddFileToCopy](Android.AndroidProjectFilesModifierContext.AddFileToCopy.md) | Declare a file to copy into the Gradle project. |
| [SetData](Android.AndroidProjectFilesModifierContext.SetData.md) | Sets data for the OnModifyAndroidProjectFiles callback. |
