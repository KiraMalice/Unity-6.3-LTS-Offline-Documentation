---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidProjectFilesModifierContext.AddFileAsGuidToCopy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidProjectFilesModifierContext.AddFileAsGuidToCopy.html"
source_sha256: bdcd14da3828a6616cbc7a8a5c4da623e2493bc9f647f273d74259bfd99fa3fb
---

# [AndroidProjectFilesModifierContext](Android.AndroidProjectFilesModifierContext.md).AddFileAsGuidToCopy

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| guid | The GUID of an asset in your Unity project. |
| destination | The path to place the asset copy. This is relative to the Gradle project root. |

### Description

Declare an asset to copy into the Gradle project.

If another file with the same destination has already been added, Unity throws an exception.
