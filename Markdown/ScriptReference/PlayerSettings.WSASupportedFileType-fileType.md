---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WSASupportedFileType-fileType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WSASupportedFileType-fileType.html"
source_sha256: 7ac91a9751169568cf664816eacf766fae001ff7cfb68471ee19ac958ddd057e
---

# [PlayerSettings.WSASupportedFileType](PlayerSettings.WSASupportedFileType.md).fileType

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public string fileType;
```

### Description

The file extension that identifies the file type.

The extension must follow the following Windows filename requirements:

- Between one and 64 characters long.
- Must begin with a period (".").
- Cannot have additional periods.
- Cannot contain the following characters: <, >, :, ", /, \, |, ?, or \*.

For example, ".jpeg".
