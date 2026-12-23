---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter-avatarSetup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter-avatarSetup.html"
source_sha256: 5e96852883a2e9e90dc70670440813a6dce79a1f8500472d5c6ee66288edbda2
---

# [ModelImporter](ModelImporter.md).avatarSetup

## Declaration

```csharp
public ModelImporterAvatarSetup avatarSetup;
```

### Description

The Avatar generation of the imported model.

This property depends on the value of [ModelImporter.animationType](ModelImporter-animationType.md):  
  
- [ModelImporterAnimationType.None](ModelImporterAnimationType.None.md) or [ModelImporterAnimationType.Legacy](ModelImporterAnimationType.Legacy.md) sets this property to [ModelImporterAvatarSetup.NoAvatar](ModelImporterAvatarSetup.NoAvatar.md) because Avatar generation does not support the None or Legacy animation types.  
  
- [ModelImporterAnimationType.Generic](ModelImporterAnimationType.Generic.md) supports any value.  
  
- [ModelImporterAnimationType.Human](ModelImporterAnimationType.Human.md) requires an avatar to import its animation. You must use either [ModelImporterAvatarSetup.CreateFromThisModel](ModelImporterAvatarSetup.CreateFromThisModel.md), [ModelImporterAvatarSetup.CopyFromOther](ModelImporterAvatarSetup.CopyFromOther.md) or set ModelImporterAvatarSetup.autoGenerateAvatarMappingIfUnspecified to true .
