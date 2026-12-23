---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidProjectFiles.SetGradlePropertiesFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidProjectFiles.SetGradlePropertiesFile.html"
source_sha256: 21807903144f8465e0f8df8fbb5214d3008a909a034f29eb836d3c30f08f1ce1
---

# [AndroidProjectFiles](Android.AndroidProjectFiles.md).SetGradlePropertiesFile

## Declaration

```csharp
public void SetGradlePropertiesFile(string path,
Unity.Android.Gradle.GradlePropertiesFile gradleProperties);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The file path to place the `gradle.properties` file at. This path is relative to the gradle project path. |
| gradleProperties | The representation of module `gradle.properties` file. |

### Description

Sets a new `gradle.properties` file.

To use this method, you must also declare your new file in [AndroidProjectFilesModifier.Setup](Android.AndroidProjectFilesModifier.Setup.md) using the [AndroidProjectFilesModifierContext.AdditionalOutputs.AddGradlePropertiesFile](Android.AndroidProjectFilesModifierContext.AdditionalOutputs.AddGradlePropertiesFile.md) method.

```csharp
using System.IO;
using Unity.Android.Gradle;
using UnityEditor.Android;

public class ModifyProjectScript : AndroidProjectFilesModifier
{
    // Define the path to the Gradle properties file
    private string _myLibGradleProperties = Path.Combine("unityLibrary", "customPlugin", "gradle.properties");

    public override AndroidProjectFilesModifierContext Setup()
    {
        var projectFilesContext = new AndroidProjectFilesModifierContext();

        projectFilesContext.Outputs.AddGradlePropertiesFile(_myLibGradleProperties);

        return projectFilesContext;
    }

    //  Modify the Android project files
    public override void OnModifyAndroidProjectFiles(AndroidProjectFiles projectFiles)
    {
        // Create an object representing a gradle.properties and set it as contents to unityLibrary/customPlugin/gradle.properties
        var gradlePropertiesFile = new GradlePropertiesFile();
        projectFiles.SetGradlePropertiesFile(_myLibGradleProperties, gradlePropertiesFile);
    }
}
```
