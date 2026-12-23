---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.Directory-temporaryFolder.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.Directory-temporaryFolder.html"
source_sha256: 53355e3f8f7f5a997331b24e0a05a2a316fa136ac72f5bf0e86a821257569dc6
---

# [Directory](Windows.Directory.md).temporaryFolder

## Declaration

```csharp
public static string temporaryFolder;
```

### Description

Returns a path to temporary folder.

On Windows Store Apps, it will be <main drive>:\Users\<user name>\AppData\Local\Packages\<package id>\TempState, directory is writeable, so you can create, read and write files to it.
In Editor, it will be <your project path>\TempState.  
  
**Note:** This property is only available on the Universal Windows Platform.
