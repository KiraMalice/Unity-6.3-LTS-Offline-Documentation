---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.Directory-roamingFolder.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.Directory-roamingFolder.html"
source_sha256: 1773c4b3f9d6e91fdc000f91b60bf41bec0a0bc41b144cdb4b24b2303331f387
---

# [Directory](Windows.Directory.md).roamingFolder

## Declaration

```csharp
public static string roamingFolder;
```

### Description

Returns a path to roaming folder.

On Windows Store Apps, it will be <main drive>:\Users\<user name>\AppData\Local\Packages\<package id>\RoamingState, directory is writeable, so you can create, read and write files to it.
In Editor, it will be <your project path>\RoamingState.  
  
**Note:** This property is only available on the Universal Windows Platform.
