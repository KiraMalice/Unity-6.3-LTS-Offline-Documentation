---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidProjectFiles.SetBuildGradleFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidProjectFiles.SetBuildGradleFile.html"
source_sha256: 12a53c660aa77505f902feefea692c1487caf243b42b95fe21648aaf223032a0
---

# [AndroidProjectFiles](Android.AndroidProjectFiles.md).SetBuildGradleFile

## Declaration

```csharp
public void SetBuildGradleFile(string path,
Unity.Android.Gradle.ModuleBuildGradleFile buildGradle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The file path to place the `build.gradle` file at. This path is relative to the gradle project path. |
| buildGradle | The representation of module build.gradle file. |

### Description

Sets a new `build.gradle` file.

To use this method, you must also declare your new file in [AndroidProjectFilesModifier.Setup](Android.AndroidProjectFilesModifier.Setup.md) using the [AndroidProjectFilesModifierContext.AdditionalOutputs.AddBuildGradleFile](Android.AndroidProjectFilesModifierContext.AdditionalOutputs.AddBuildGradleFile.md) method.

```csharp
using System.IO;
using Unity.Android.Gradle;
using UnityEditor.Android;

public class ModifyProjectScript : AndroidProjectFilesModifier
{
    // Define the path to the Gradle file
    private string _myLibBuildGradle = Path.Combine("unityLibrary", "customPlugin", "build.gradle");

    // Configure the required settings/outputs to modify the Android project files
    public override AndroidProjectFilesModifierContext Setup()
    {
        var projectFilesContext = new AndroidProjectFilesModifierContext();

        // Inform the build system about the files to be generated during the build process
        projectFilesContext.Outputs.AddBuildGradleFile(_myLibBuildGradle);

        return projectFilesContext;
    }

    //  Modify the Android project files
    public override void OnModifyAndroidProjectFiles(AndroidProjectFiles projectFiles)
    {
        // Create an object representing a build.gradle and set it as contents to unityLibrary/customPlugin/build.gradle
        var buildGradleFile = new ModuleBuildGradleFile();
        projectFiles.SetBuildGradleFile(_myLibBuildGradle, buildGradleFile);
    }
}
```
