---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidProjectFiles.AdditionalLibrariesBuildGradleFiles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidProjectFiles.AdditionalLibrariesBuildGradleFiles.html"
source_sha256: b4436ec7fe39c0b5c0b1261c162f74c7c66c476f7dd324c3d103198d6174e85f
---

# [AndroidProjectFiles](Android.AndroidProjectFiles.md).AdditionalLibrariesBuildGradleFiles

## Declaration

```csharp
public IReadOnlyDictionary<string,ModuleBuildGradleFile> AdditionalLibrariesBuildGradleFiles;
```

### Description

A representation of the `build.gradle` files that were added to plug-ins (libraries) that didn't have a `build.gradle` file.

Files are located in `unityLibrary/{pluginName}/build.gradle`.  
  
 If you have a plug-in called `myLibrary` that doesn't contain `build.gradle` file, the file will be generated and placed in `unityLibrary/mylibrary.androidlib/build.gradle`. You can use this path to access the file object in this dictionary.

```csharp
using System.IO;
using UnityEditor.Android;
using Unity.Android.Gradle;

public class ModifyProjectScript : AndroidProjectFilesModifier
{
    public override void OnModifyAndroidProjectFiles(AndroidProjectFiles projectFiles)
    {
        // Add a Google() repository to a build.gradle file in mylibrary.androidlib library
        var myLibraryBuildGradle = projectFiles.AdditionalLibrariesBuildGradleFiles[Path.Combine("unityLibrary", "mylibrary.androidlib", "build.gradle")];
        myLibraryBuildGradle.Repositories.AddRepository(Repositories.Google);
    }
}
```
