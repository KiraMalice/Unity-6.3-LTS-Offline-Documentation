---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.ExternalFileReference.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.ExternalFileReference.html"
source_sha256: 66b360c8e4506488a041e14108107c93dce4bcc28898f30a5c5e253114c9cbcb
---

# ExternalFileReference

struct in
UnityEditor.Build.Content

## Declaration

```csharp

```

### Description

Desribes an externally referenced file. This is returned as part of the [WriteResult](Build.Content.WriteResult.md) when writing a serialized file.

### Properties

| Property | Description |
| --- | --- |
| [filePath](Build.Content.ExternalFileReference-filePath.md) | The path of the file that is referenced. |
| [guid](Build.Content.ExternalFileReference-guid.md) | A GUID that represents the file being referenced. This GUID might be used to locate default editor resources, but generally pathName is used to identify externally referenced files. |
| [type](Build.Content.ExternalFileReference-type.md) | The lookup resolution index for the GUID field in the editor. This is used in conjunction with the GUID internally and should not be modified. |
