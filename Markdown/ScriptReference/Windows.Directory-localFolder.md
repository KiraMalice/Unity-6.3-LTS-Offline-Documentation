---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.Directory-localFolder.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.Directory-localFolder.html"
source_sha256: ab01f5459684013ee596c3de7d79ac97e43bd5b156484433f706c8512afb1a47
---

# [Directory](Windows.Directory.md).localFolder

## Declaration

```csharp
public static string localFolder;
```

### Description

Returns a path to local folder.

On Windows Store Apps, it will be <main drive>:\Users\<user name>\AppData\Local\Packages\<package id>\LocalState, directory is writeable, so you can create, read and write files to it.
In Editor, it will be <your project path>\LocalState.  
  
**Note:** This property is only available on the Universal Windows Platform.
