---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidProjectFilesModifierContext.AddDirectoryToCopy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidProjectFilesModifierContext.AddDirectoryToCopy.html"
source_sha256: 0eee1b92cbab52678592f3d33732373a9dbb7f7195422532573b7c8b42c11d78
---

# [AndroidProjectFilesModifierContext](Android.AndroidProjectFilesModifierContext.md).AddDirectoryToCopy

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| source | The path to the source directory. This can be an absolute or relative path. If it's relative, the root of the path is the Unity project's root. |
| destination | The path to place the directory copy. This is relative to the Gradle project root. |
| includePattern | A Regex filter to include files. Default value is 'null' |
| excludePattern | A Regex filter to exclude files. Default value is '\.meta$' |

### Description

Declare a directory to copy into the Gradle project.

If any files in the directory copy have the same destination as a file that has already been added, Unity throws an exception.
