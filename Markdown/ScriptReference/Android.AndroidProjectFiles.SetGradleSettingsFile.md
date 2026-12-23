---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidProjectFiles.SetGradleSettingsFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidProjectFiles.SetGradleSettingsFile.html"
source_sha256: e3ab03488e1db258a27ad913a653863f8e691aa1b79447be3d03547f50e0b5cd
---

# [AndroidProjectFiles](Android.AndroidProjectFiles.md).SetGradleSettingsFile

## Declaration

```csharp
public void SetGradleSettingsFile(string path,
Unity.Android.Gradle.GradleSettingsFile gradleSettings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The file path to place the `settings.gradle` file at. This path is relative to the gradle project path. |
| gradleSettings | The representation of module `settings.gradle` file. |

### Description

Sets a new `settings.gradle` file.

To use this method, you must also declare your new file in [AndroidProjectFilesModifier.Setup](Android.AndroidProjectFilesModifier.Setup.md) using the [AndroidProjectFilesModifierContext.AdditionalOutputs.AddGradleSettingsFile](Android.AndroidProjectFilesModifierContext.AdditionalOutputs.AddGradleSettingsFile.md) method.

```csharp
using System.IO;
using Unity.Android.Gradle;
using UnityEditor.Android;

public class ModifyProjectScript : AndroidProjectFilesModifier
{
    // Define the path to the Gradle settings file
    private string _myLibGradleSettings = Path.Combine("unityLibrary", "customPlugin", "settings.gradle");

    // Configure the required settings/outputs to modify the Android project files
    public override AndroidProjectFilesModifierContext Setup()
    {
        var projectFilesContext = new AndroidProjectFilesModifierContext();

        projectFilesContext.Outputs.AddGradleSettingsFile(_myLibGradleSettings);

        return projectFilesContext;
    }

    //  Modify the Android project files
    public override void OnModifyAndroidProjectFiles(AndroidProjectFiles projectFiles)
    {
        // Create an object representing a settings.gradle and set it as contents to unityLibrary/customPlugin/settings.gradle
        var gradleSettingsFile = new GradleSettingsFile();
        projectFiles.SetGradleSettingsFile(_myLibGradleSettings, gradleSettingsFile);
    }
}
```
