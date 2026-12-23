---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidProjectFilesModifierContext.AddDirectoryAsGuidToCopy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidProjectFilesModifierContext.AddDirectoryAsGuidToCopy.html"
source_sha256: 00c825cdbe297ffdb682f2808d4a79399fdcac19aae9e6bf3720b86330be6358
---

# [AndroidProjectFilesModifierContext](Android.AndroidProjectFilesModifierContext.md).AddDirectoryAsGuidToCopy

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| guid | The GUID of a directory in your Unity project. |
| destination | The path to place the directory copy. This is relative to the Gradle project root. |
| includePattern | A Regex filter to include files. Default value is 'null' |
| excludePattern | A Regex filter to exclude files. Default value is '\.meta$' |

### Description

Declare a directory to copy into the Gradle project.

If any files in the directory copy have the same destination as a file that has already been added, Unity throws an exception.
