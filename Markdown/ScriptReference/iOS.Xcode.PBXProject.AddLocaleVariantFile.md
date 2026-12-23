---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.AddLocaleVariantFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.AddLocaleVariantFile.html"
source_sha256: 81e3465db478b8f7ac8605c472fc5b3916789d4259fc24eea8a312ebdb4da52b
---

# [PBXProject](iOS.Xcode.PBXProject.md).AddLocaleVariantFile

## Declaration

```csharp
public void AddLocaleVariantFile(string groupName,
string code,
string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| groupName | The name of the variant group where the Locale will be added. |
| code | The identifier of the provided Locale. |
| path | The path of the directories containing the ‘InfoPlist.string’ files for different locales. |

### Description

Adds Locale to Variant Group of Xcode Project for iOS platform.
