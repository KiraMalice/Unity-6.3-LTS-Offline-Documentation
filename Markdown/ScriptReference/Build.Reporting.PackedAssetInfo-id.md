---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Reporting.PackedAssetInfo-id.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Reporting.PackedAssetInfo-id.html"
source_sha256: 7090006f5aabb3aade5bccea762fd39f04c13fbdf4f87aa6225fe6f2d0855e70
---

# [PackedAssetInfo](Build.Reporting.PackedAssetInfo.md).id

## Declaration

```csharp
public long id;
```

### Description

Local file id of the object

For Serialized Files this is the local file id of the object in the file in the build output. It will be unique within that file.
During the builds ids are reassigned, so this id will be different from the id of the object in its source scene or asset.  
  
This ID is 0 for the content of .resS and .resource files.
