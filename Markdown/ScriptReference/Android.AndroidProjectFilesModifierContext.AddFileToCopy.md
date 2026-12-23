---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidProjectFilesModifierContext.AddFileToCopy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidProjectFilesModifierContext.AddFileToCopy.html"
source_sha256: 05fe031b61925b51c3d830ca2d741f81bed0af0f7e83fda9691d171753e37b60
---

# [AndroidProjectFilesModifierContext](Android.AndroidProjectFilesModifierContext.md).AddFileToCopy

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| source | The path to a source file. This can be an absolute or relative path. If it's relative, the root of the path is the Unity project's root. |
| destination | The path to place the file copy. This is relative to the Gradle project root. |

### Description

Declare a file to copy into the Gradle project.

If another file with the same destination has already been added, Unity throws an exception.
