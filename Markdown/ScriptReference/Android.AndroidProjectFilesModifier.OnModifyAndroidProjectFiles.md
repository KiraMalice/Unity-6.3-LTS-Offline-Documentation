---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidProjectFilesModifier.OnModifyAndroidProjectFiles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidProjectFilesModifier.OnModifyAndroidProjectFiles.html"
source_sha256: 5437e495db0da4b9739cd93ae4411020c5c92e7400e51039a85bae23e4f5be58
---

# [AndroidProjectFilesModifier](Android.AndroidProjectFilesModifier.md).OnModifyAndroidProjectFiles

## Declaration

```csharp
public void OnModifyAndroidProjectFiles(Android.AndroidProjectFiles projectFiles);
```

### Description

A callback for modifying files in the Android Gradle project after Unity Editor creates it.

Unity invokes this callback after it creates the Android Gradle project. Use this method to modify Android Gradle project files. This callback passes an [AndroidProjectFiles](Android.AndroidProjectFiles.md) object which contains C# representations of Android Gradle project files. For information on when Unity invokes this method during the build process, refer to [How Unity builds Android applications](../Manual/how-unity-builds-android-applications.md).  
  
**Note**: You can use this method to modify Android Gradle project files in custom modules only.
