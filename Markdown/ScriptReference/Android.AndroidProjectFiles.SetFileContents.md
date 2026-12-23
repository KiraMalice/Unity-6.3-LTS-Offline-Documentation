---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidProjectFiles.SetFileContents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidProjectFiles.SetFileContents.html"
source_sha256: 0dadfeb5f679bb7bd25a4eb56c0c1b22265f5a43ae13e2a31e67d2577ba7f5d0
---

# [AndroidProjectFiles](Android.AndroidProjectFiles.md).SetFileContents

## Declaration

```csharp
public void SetFileContents(string path,
string contents);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The file to write to. This path is relative to the Gradle project path. |
| contents | The string content to write to the file. Unity encodes the string as UTF-8 when it writes the file. |

### Description

Sets the content of a new file to the specified string.

To use this method, you must first declare the new file in [AndroidProjectFilesModifier.Setup](Android.AndroidProjectFilesModifier.Setup.md) using the [AndroidProjectFilesModifierContext.AdditionalOutputs.AddFileWithContents](Android.AndroidProjectFilesModifierContext.AdditionalOutputs.AddFileWithContents.md) method.  
  
The following example declares a new text file in the `Setup` method and writes string content to it during the build.

```csharp
using UnityEditor.Android;

public class ModifyProjectScript : AndroidProjectFilesModifier
{
    // Configure the required settings/outputs to modify the Android project files.
    public override AndroidProjectFilesModifierContext Setup()
    {
        var projectFilesContext = new AndroidProjectFilesModifierContext();

        // Declare the new file.
        projectFilesContext.Outputs.AddFileWithContents("AdditionalContent/ModifyProjectTextFile.txt");

        return projectFilesContext;
    }

    // Modify the Android project files.
    public override void OnModifyAndroidProjectFiles(AndroidProjectFiles projectFiles)
    {
        // Set the file contents. This requires the file to be added to the outputs in the Setup method.
        projectFiles.SetFileContents("AdditionalContent/ModifyProjectTextFile.txt", "This was created in the OnModifyAndroidProjectFiles method");
    }
}
```

---

## Declaration

```csharp
public void SetFileContents(string path,
byte[] contents);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The file to write to. This path is relative to the Gradle project path. |
| contents | The byte array content to write to the file. |

### Description

Sets the content of a new file to the specified bytes.

To use this method, you must first declare the new file in [AndroidProjectFilesModifier.Setup](Android.AndroidProjectFilesModifier.Setup.md) using the [AndroidProjectFilesModifierContext.AdditionalOutputs.AddFileWithContents](Android.AndroidProjectFilesModifierContext.AdditionalOutputs.AddFileWithContents.md) method.  
  
The following example declares a new file in the `Setup` method and writes byte array content to it during the build.

```csharp
using UnityEditor.Android;

public class ModifyProjectScript : AndroidProjectFilesModifier
{
    // Configure the required settings/outputs to modify the Android project files.
    public override AndroidProjectFilesModifierContext Setup()
    {
        var projectFilesContext = new AndroidProjectFilesModifierContext();

        // Declare the new file.
        projectFilesContext.Outputs.AddFileWithContents("AdditionalContent/ModifyProjectBinaryFile.bin");

        return projectFilesContext;
    }

    // Modify the Android project files.
    public override void OnModifyAndroidProjectFiles(AndroidProjectFiles projectFiles)
    {
        // Set the file contents. This requires the file to be added to the outputs in the Setup method.
        byte[] contents = new byte[] { 0x01, 0x02, 0x03, 0x04 };
        projectFiles.SetFileContents("AdditionalContent/ModifyProjectBinaryFile.bin", contents);
    }
}
```
