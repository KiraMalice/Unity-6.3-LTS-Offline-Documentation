---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.ContentBuildInterface.WriteGameManagersSerializedFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.ContentBuildInterface.WriteGameManagersSerializedFile.html"
source_sha256: 1853b7ba03ec361502a7bd0dd0232834d4b738fcf1c24080f7f38357d7f9febc
---

# [ContentBuildInterface](Build.Content.ContentBuildInterface.md).WriteGameManagersSerializedFile

## Declaration

```csharp
public static Build.Content.WriteResult WriteGameManagersSerializedFile(string outputFolder,
Build.Content.WriteManagerParameters parameters);
```

### Parameters

| Parameter | Description |
| --- | --- |
| outputFolder | The location to write the file to. |
| parameters | The set of parameters used to write the file. |

### Returns

**WriteResult**
The detailed results from writing the file.

### Description

Writes the current settings of internal Unity game manager classes to the 'globalgamemanagers' file on disk.

Internal use only. See note on [ContentBuildInterface](Build.Content.ContentBuildInterface.md).
