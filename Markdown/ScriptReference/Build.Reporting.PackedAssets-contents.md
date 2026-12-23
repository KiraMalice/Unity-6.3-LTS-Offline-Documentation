---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Reporting.PackedAssets-contents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Reporting.PackedAssets-contents.html"
source_sha256: a71d089fa66a412fbd8ac5f0bd4418ef340e1f3bb53b799f0ec3e35809bb2395
---

# [PackedAssets](Build.Reporting.PackedAssets.md).contents

## Declaration

```csharp
public PackedAssetInfo[] contents;
```

### Description

An array of [PackedAssetInfo](Build.Reporting.PackedAssetInfo.md) objects that holds information about the content portion of the referenced file.

A Serialized File is made up of a header section, and then a flat list of the objects, in their binary serialized form.
Each entry in the PackedAssetInfo array corresponds to one of these serialized objects, in the order they are saved in the file.  
  
Similarly a .resS or .resource file is made of a sequence of binary blobs of audio, video, texture, mesh or other large data types. The PackedAssetInfo array has an entry for each of these blobs.
